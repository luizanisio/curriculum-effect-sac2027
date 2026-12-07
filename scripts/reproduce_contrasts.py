#!/usr/bin/env python
"""Recompute the Bayesian contrasts of the paper from the per-document scores.

Needs only this repository and CPU: no GPU, no corpus text, no lb-ds.

For every Bayesian CSV in results/<setting>/bayesiana/, the script
  1. reads the per-document F1 of each protocol from comparacao_<corpus>(todos).csv.gz;
  2. drops documents missing in any protocol of the contrast set (as the pipeline does);
  3. runs baycomp.CorrelatedTTest (Corani & Benavoli, 2015) on each ordered pair with the
     calibrated margin (ROPE) of the target and classifies it at 0.95;
  4. compares mean difference, probabilities, verdict and n with the stored CSV, and the
     verdict counts at 0.5x, 1x and 2x the margin with the stored *_sensibilidade_rope.csv.

The replica contrasts (results/<setting>/calibracao_rope/bayesiana/) come from a separate
comparison whose per-document scores are not distributed; for them the script checks that every
stored pair is equivalent at the calibrated margin.

It then checks the 39 cells of Table 3 (13 contrasts x 3 settings, reference cell of each
setting) and the "Mean of B" row against the values printed in the paper, and, with --write,
saves them to results/key_contrasts.csv.

Usage (from the repository root):
    pip install baycomp==1.0.3 pandas numpy scipy     # or the environment in environment/
    python scripts/reproduce_contrasts.py             # verify everything (about one minute)
    python scripts/reproduce_contrasts.py --write     # also write results/key_contrasts.csv

Exit code 0 when everything matches, 1 otherwise.
"""
import argparse
from decimal import ROUND_HALF_UP, Decimal
import glob
import os
import re
import sys

import numpy as np
import pandas as pd
from baycomp import CorrelatedTTest
from scipy import stats

THRESHOLD = 0.95
TOL = 1e-9

SETTINGS = {  # setting -> (per-document file, reference cell (target, metric))
    "legal": ("comparacao_summa(todos).csv.gz", ("Likert", "bertscore")),
    "biomedical": ("comparacao_pubmed(todos).csv.gz", ("global", "rouge_l")),
    "clinical": ("comparacao_semclinbr(todos).csv.gz", ("global", "rouge_l")),
}

# Calibrated margins of the paper (Section "Calibrated margins"; 00_rope_sugerido.md)
MARGINS = {
    "legal": {"Likert": 0.0153, "MetaDados": 0.0179},
    "biomedical": {"global": 0.0030, "Sentencas": 0.0022, "MetaDados": 0.0058},
    "clinical": {"global": 0.0188, "Relacoes": 0.0401, "Entidades": 0.0162},
}

TARGETS = ("Likert", "MetaDados", "global", "Sentencas", "Entidades", "Relacoes")
METRICS = {"bertscore": "bertscore", "sbert_medio": "sbert_medio", "rouge_l": "rouge", "rouge_2": "rouge2"}

# Table 3 of the paper: (first, second, contrast set) -> {setting: (verdict, mean difference)}
VERDICT_SYMBOL = {"superior": ">", "equivalente": "=", "inferior": "<", "incerto": "?"}
VERDICT_EN = {"superior": "superior", "equivalente": "equivalent", "inferior": "inferior",
              "incerto": "inconclusive"}
TABLE3 = [
    ("B", "A", "q1_ajuste_fino", (">", +0.060), (">", +0.216), (">", +0.172)),
    ("B16", "C", "q6a_fusao", (">", +0.049), (">", +0.016), (">", +0.049)),
    ("D17", "D18", "q2a_cl_controlado", ("=", -0.001), ("=", +0.000), ("=", -0.005)),
    ("B16", "D16", "q2a_cl_controlado", ("=", +0.002), ("=", -0.001), ("?", -0.012)),
    ("D7", "B", "q2b_cl_puro", ("=", -0.002), ("?", -0.006), ("=", +0.007)),
    ("D9", "D7", "q5_anti_curriculo", ("=", +0.001), ("?", -0.006), ("=", -0.002)),
    ("D5", "D6", "q3b_direcao_sem_cl", ("=", +0.003), ("=", +0.000), ("?", +0.003)),
    ("D4", "D3", "q3a_direcao_com_cl", ("?", +0.021), (">", +0.031), ("?", +0.043)),
    ("D19", "D20", "q4b_unfreeze", ("=", +0.000), ("=", -0.002), ("?", +0.009)),
    ("D19", "C", "q4b_unfreeze", ("=", +0.005), ("<", -0.016), ("?", -0.008)),
    ("D21", "D17", "q6a_fusao", ("=", +0.001), ("=", -0.000), ("?", -0.018)),
    ("D24", "B", "q6b_fusao_granular", ("=", -0.001), (">", +0.012), (">", +0.040)),
    ("D14", "D13", "q6c_transicao_regime", ("=", +0.003), ("=", +0.000), ("=", -0.002)),
]
MEAN_B = {"legal": 0.826, "biomedical": 0.884, "clinical": 0.689}
PROF = "★Prof"  # synthetic teacher column (score 1.0) in the legal overview set


def round_half_up(value, places):
    return float(Decimal(str(value)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


def paper_rounding(mean, printed):
    """'exact' if the paper prints the 3-decimal rounding of the mean difference; 'double' if it
    prints the rounding of the 4-decimal value (e.g. -0.00548 -> -0.0055 -> -0.006); else None."""
    if abs(round_half_up(mean, 3) - printed) < 5e-4:
        return "exact"
    if abs(round_half_up(round_half_up(mean, 4), 3) - printed) < 5e-4:
        return "double"
    return None


def test_pair(x, y, rope):
    """Same computation as lb-ds: difference reported as x - y (positive = x better)."""
    post = CorrelatedTTest(np.asarray(x, float), np.asarray(y, float), rope=rope)
    p_left, p_rope, p_right = post.probs()
    probs = {"superior": p_left, "equivalente": p_rope, "inferior": p_right}
    best = max(probs, key=probs.get)
    verdict = best if probs[best] >= THRESHOLD else "incerto"
    mean, var, df = -float(post.mean), float(post.var), float(post.df)
    half = float(stats.t.ppf(0.975, df) * np.sqrt(var)) if var > 0 else 0.0
    return {"p_left": p_left, "p_rope": p_rope, "p_right": p_right, "verdict": verdict,
            "mean": mean, "ci_low": mean - half, "ci_high": mean + half}


def protocol_columns(columns, target, metric):
    """Map protocol label (A, B, D1a, ...) -> column of its F1 for the given cell."""
    suffix = f"_{'(global)' if target == 'global' else target}_{METRICS[metric]}_F1"
    out = {}
    for col in columns:
        if col.endswith(suffix):
            model = col[: -len(suffix)]
            m = re.fullmatch(r"[^()]+(?:\(([^)]*)\))?", model)
            if m:
                out[(m.group(1) or "A").lower()] = col
    return out


def parse_name(path):
    stem = os.path.basename(path)[len("bayes_"):-len(".csv")]
    for metric in METRICS:
        if stem.endswith("_" + metric):
            rest = stem[: -len(metric) - 1]
            for target in TARGETS:
                if rest.endswith("_" + target):
                    return rest[: -len(target) - 1], target, metric
    raise ValueError(f"unexpected file name: {path}")


def check_file(path, scores, setting, problems):
    set_name, target, metric = parse_name(path)
    stored = pd.read_csv(path, encoding="utf-8-sig")
    labels = list(dict.fromkeys(stored["linha"].astype(str)))
    rope = float(stored["rope"].iloc[0])
    replicas = set_name.startswith("replicas")
    if not replicas and abs(rope - MARGINS[setting][target]) > 1e-12:
        problems.append(f"{path}: margin {rope} differs from the calibrated {MARGINS[setting][target]}")

    cols = protocol_columns(scores.columns, target, metric)
    if replicas and not all(lab.lower() in cols for lab in labels):
        # D1a/D1b come from the calibration comparison (06_compara_d1ab.yaml), whose
        # per-document scores are not in this repository: check the stored verdicts only.
        return set_name, target, metric, None, int(stored["n"].iloc[0]), 0.0, stored
    data = pd.DataFrame(index=scores.index)
    for lab in labels:
        if lab != PROF:
            data[lab] = scores[cols[lab.lower()]]
    data = data.dropna()
    if PROF in labels:
        data[PROF] = 1.0

    results, max_dev = {}, 0.0
    for _, row in stored.iterrows():
        a, b = str(row["linha"]), str(row["coluna"])
        r = test_pair(data[a], data[b], rope)
        results[(a, b)] = r
        dev = max(abs(r["mean"] - row["diferenca_media"]), abs(r["p_left"] - row["p_esquerda"]),
                  abs(r["p_rope"] - row["p_rope"]), abs(r["p_right"] - row["p_direita"]))
        max_dev = max(max_dev, dev)
        if dev > TOL or r["verdict"] != row["classificacao"] or len(data) != row["n"]:
            problems.append(f"{os.path.basename(path)} {a} vs {b}: recomputed {r['verdict']} "
                            f"{r['mean']:+.6f} (n={len(data)}), stored {row['classificacao']} "
                            f"{row['diferenca_media']:+.6f} (n={row['n']})")

    sens_path = path[:-4] + "_sensibilidade_rope.csv"
    if os.path.exists(sens_path):
        sens = pd.read_csv(sens_path, encoding="utf-8-sig")
        seen, pairs = set(), []
        for a, b in results:                      # first orientation of each pair, CSV order
            if frozenset((a, b)) not in seen:
                seen.add(frozenset((a, b)))
                pairs.append((a, b))
        for factor, (_, srow) in zip((0.5, 1.0, 2.0), sens.iterrows()):
            v = [test_pair(data[a], data[b], rope * factor)["verdict"] for a, b in pairs]
            got = (v.count("equivalente"), v.count("incerto"), v.count("superior") + v.count("inferior"))
            want = (int(srow["equivalente"]), int(srow["incerto"]), int(srow["superior"]) + int(srow["inferior"]))
            if got != want:
                problems.append(f"{os.path.basename(sens_path)} x{factor}: recomputed "
                                f"equiv/inconcl/decided {got}, stored {want}")
    return set_name, target, metric, results, len(data), max_dev, stored


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", default=os.path.join(os.path.dirname(__file__), "..", "results"))
    ap.add_argument("--write", action="store_true", help="write results/key_contrasts.csv")
    args = ap.parse_args()

    problems, notes, key_rows = [], [], []
    for setting, (scores_file, (ref_target, ref_metric)) in SETTINGS.items():
        base = os.path.join(args.results, setting)
        scores = pd.read_csv(os.path.join(base, scores_file), compression="gzip", encoding="utf-8-sig")
        scores = scores.set_index(scores.columns[0])
        files = sorted(f for f in glob.glob(os.path.join(base, "bayesiana", "bayes_*.csv"))
                       + glob.glob(os.path.join(base, "calibracao_rope", "bayesiana", "bayes_*.csv"))
                       if not f.endswith("_sensibilidade_rope.csv"))
        n_files, n_pairs, n_replicas, worst, by_cell = 0, 0, 0, 0.0, {}
        for f in files:
            set_name, target, metric, res, n, dev, stored = check_file(f, scores, setting, problems)
            if set_name.startswith("replicas"):
                n_replicas += 1
                if (stored["classificacao"] != "equivalente").any():
                    problems.append(f"{os.path.basename(f)}: a replica pair is not equivalent")
                if res is None:
                    continue
            n_files += 1
            n_pairs += len(res)
            worst = max(worst, dev)
            by_cell[(set_name, target, metric)] = (res, n, stored)
        print(f"{setting:10s} {n_files:3d} files, {n_pairs:5d} ordered pairs recomputed "
              f"(max |deviation| from the stored CSVs {worst:.1e}); "
              f"{n_replicas} replica files, all pairs equivalent")

        col = 3 + list(SETTINGS).index(setting)
        for row in TABLE3:
            first, second, set_name = row[:3]
            exp_symbol, exp_mean = row[col]
            res, n, _ = by_cell[(set_name, ref_target, ref_metric)]
            r = res[(first, second)]
            symbol = VERDICT_SYMBOL[r["verdict"]]
            rounding = paper_rounding(r["mean"], exp_mean)
            ok = symbol == exp_symbol and rounding is not None
            if rounding == "double":
                notes.append(f"Table 3, {setting}, {first} vs {second}: the paper prints "
                             f"{exp_mean:+.3f}, the rounding of {round_half_up(r['mean'], 4):+.4f}; "
                             f"the mean difference is {r['mean']:+.5f} ({round_half_up(r['mean'], 3):+.3f}). "
                             f"Same verdict ({symbol}).")
            if not ok:
                problems.append(f"Table 3, {setting}, {first} vs {second}: recomputed {symbol} "
                                f"{r['mean']:+.3f}, paper {exp_symbol} {exp_mean:+.3f}")
            key_rows.append({
                "setting": setting, "contrast": f"{first} vs {second}", "contrast_set": set_name,
                "target": ref_target, "metric": ref_metric, "n_documents": n,
                "margin": MARGINS[setting][ref_target], "mean_difference": round(r["mean"], 6),
                "ci95_low": round(r["ci_low"], 6), "ci95_high": round(r["ci_high"], 6),
                "p_first_better": round(r["p_left"], 6), "p_equivalent": round(r["p_rope"], 6),
                "p_second_better": round(r["p_right"], 6), "verdict": VERDICT_EN[r["verdict"]],
                "symbol": symbol, "paper": f"{exp_symbol} {exp_mean:+.3f}", "matches_paper": ok,
                "paper_rounding": rounding or "",
            })
        _, _, stored = by_cell[("q1_ajuste_fino", ref_target, ref_metric)]
        mean_b = float(stored.loc[(stored["linha"] == "B") & (stored["coluna"] == "A"), "media_linha"].iloc[0])
        if round(mean_b, 3) != MEAN_B[setting]:
            problems.append(f"Table 3, {setting}, mean of B: {mean_b:.4f}, paper {MEAN_B[setting]}")

    ok39 = sum(r["matches_paper"] for r in key_rows)
    print(f"Table 3: {ok39}/{len(key_rows)} cells match the paper (verdict and mean difference)")
    for n in notes:
        print("  note: " + n)
    if args.write:
        out = os.path.join(args.results, "key_contrasts.csv")
        pd.DataFrame(key_rows).to_csv(out, index=False, encoding="utf-8")
        print(f"written: {os.path.normpath(out)}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        print("\n".join("  " + p for p in problems[:50]))
        return 1
    print("All recomputed contrasts match the stored results.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
