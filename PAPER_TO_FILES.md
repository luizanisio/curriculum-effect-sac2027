# Paper to files

Where each number of the paper comes from. Paths are relative to the repository root; `<setting>` is `legal`,
`biomedical` or `clinical`. File and column names come from the `lb-ds` pipeline, in Portuguese (vocabulary in
[`results/README.md`](results/README.md#reading-the-files)).

**Quick check (CPU only, about a minute):** `python scripts/reproduce_contrasts.py` recomputes every Bayesian contrast
from the per-document scores, the margin sensitivity and the 39 cells of Table 3, and compares them with the stored
files and with the paper.

**Reference cell** of each setting (used for every value reported without an explicit metric):
- legal: BERTScore on `Likert`, the composite block;
- biomedical and clinical: ROUGE-L on `(global)`, the whole output, named `global` in file names.

Bayesian files are named `results/<setting>/bayesiana/bayes_<set>_<target>_<metric>.csv`. Each ordered pair of
protocols is one row:
- `linha` minus `coluna`;
- columns `diferenca_media`, `ic_inf`/`ic_sup` (95% credible interval) and `classificacao`.

## Method

| In the paper | File | Where |
|---|---|---|
| Split sizes (legal 13,788 / 1,976 / 3,948; biomedical 14,996 / 2,499 / 2,500; clinical 697 / 103 / 197) | `experiments/<setting>/dados/divisao_*.csv` | Column `alvo`; legal keeps `fold <= 10`. `python -m lbds treinar --datasets 04_treinar_<id>.yaml` prints the counts |
| Difficulty bands | Same files | Columns `dificuldade`, `dificuldade_int` |
| Random blocks of D18 (seed 3407) | `experiments/<setting>/dados/divisao_*_blocos.csv` | Column `bloco`; script `gerar_divisao_blocos_d18.py` |
| Protocol grid (Table 1), stages and regimes | `experiments/<setting>/04_treinar_<id>.yaml` | One file per protocol |
| Hyperparameters (learning rate, warm-up, rank, α, precision, effective batch) | `results/RESUMO_EXPERIMENTOS.md`, `results/INFORMACOES_TREINAMENTO.md` | Sections 1–3 |
| Serving precision (4-bit for 7B, 16-bit for 1.5B) and inference settings | `experiments/<setting>/05_extracao_<id>_teste.yaml` | `quantization`, `temperature`, `tentativas` |
| Calibrated margins (legal `Likert` 0.0153, `MetaDados` 0.0179; biomedical `(global)` 0.0030, `Sentencas` 0.0022, `MetaDados` 0.0058; clinical `(global)` 0.0188, `Relacoes` 0.0401, `Entidades` 0.0162) | `results/<setting>/calibracao_rope/estatisticas/00_rope_sugerido.md` | Column "Suggested ROPE"; transcribed into `experiments/<setting>/06_compara_todos.yaml` (`rope_por_campo`) |
| Replicas D1, D1a, D1b equivalent at the calibrated margin | `results/<setting>/calibracao_rope/bayesiana/bayes_replicas_d1_*.csv` | `classificacao` = `equivalente` in every row |
| Likert margin 0.03 | `results/legal/llm-as-a-judge/RESUMO_AVALIACAO_LLM.md` | Section 3 (0.0314; see the note in the main README) |
| Judge agreement (Light's κ 0.85 [0.79; 0.89], Fleiss' κ 0.71) | `results/legal/llm-as-a-judge/judge_consistency.md` | — |
| Legal-domain encoder for BERTScore/SBERT | `results/legal/relatorio_analise.md` | Table "Modelos Utilizados nas Métricas" |

## Results

| In the paper | File | Where |
|---|---|---|
| **Table 3** (13 contrasts × 3 settings) | `results/key_contrasts.csv` | One row per cell, written by `scripts/reproduce_contrasts.py --write` from `bayes_<set>_<reference cell>.csv`. Two biomedical mean differences are printed in the paper after double rounding (D9 vs D7: −0.00548, printed −0.006; D19 vs D20: −0.00147, printed −0.002); the verdicts are unaffected |
| Table 3, "Mean of B" (0.826 / 0.884 / 0.689) | `bayes_q1_ajuste_fino_<reference cell>.csv` | Column `media_linha` of the row B × A |
| Legal: B > C, +0.054 [+0.048; +0.061]; C ≈ A, +0.006 | `results/legal/bayesiana/bayes_q1_ajuste_fino_Likert_bertscore.csv` | Rows B × C and C × A |
| Legal: all-LoRA protocols form one equivalent block; every protocol with a full fine-tuning stage is 0.04–0.09 below B | `results/legal/bayesiana/bayes_panorama_geral_Likert_bertscore.csv` | Rows B × <protocol> |
| Clinical: B superior to every protocol with a full fine-tuning stage, +0.047 (C) to +0.125 (D11) | `results/clinical/bayesiana/bayes_panorama_geral_global_rouge_l.csv` | Rows B × C, B × D11 |
| Biomedical: C > B, +0.051 | `results/biomedical/bayesiana/bayes_q1_ajuste_fino_global_rouge_l.csv` | Row C × B |
| Title ROUGE-L 0.60 (B) vs 1.00 (B16) | `results/biomedical/graficos/boxplot_ROUGEL_title_F1.md` | Column "Média", rows `Qwen1.5B(b)`, `Qwen1.5B(b16)` |
| Ordering, capacity scaling and boundary paragraphs ("in every legal cell", Q2a–Q6c) | `results/<setting>/bayesiana/bayes_<set>_<target>_<metric>.csv` | All cells of the set; prefixes in [`results/README.md`](results/README.md#reading-the-files) |
| Instances up to the best checkpoint (D4 vs C in the legal setting; D1 and D3 with 5% fewer in the biomedical setting; granular protocols 2–3× B) | `results/legal/graficos/custo_f1_bertscore_Likert.md`, `results/{biomedical,clinical}/graficos/custo_f1_rouge_(global).md` | Columns `Instances`, `Tokens`; `Eval Loss` (lowest marked) |
| Profile by opening full-fine-tuning stage (biomedical 0.83 < 0.90 < 0.93 ≈ 0.93) | `bayes_q3a_direcao_com_cl_*`, `bayes_q3b_direcao_sem_cl_*`, `bayes_panorama_geral_*` | Columns `media_linha`/`media_coluna`; also `results/<setting>/relatorio_analise.md` ("F1-Score Global por Técnica") |
| Invalid JSON rates (legal 0.1–0.5% LoRA, 3.3–5.2% full and swap, 5.9–7.3% D1/D3/D11; other settings ≤ 4.1%) | `results/<setting>/RESUMO_EXTRACOES.md` | Column `% Erro` per protocol |
| D25 −0.102 against D24 (clinical) | `results/clinical/bayesiana/bayes_q6b_fusao_granular_global_rouge_l.csv` | Row D25 × D24 |
| External reference: D24 0.70 vs ClinicalNERpt 0.67 (macro of strict micro-F1, 6 categories) | `results/clinical/avaliacao_ner/comparacao_baseline.md` | Generated by `experiments/clinical/08_baseline_clinicalnerpt.py` |
| **Table 4** (judge): mean, ≥3 (%), invalid outputs | `results/legal/llm-as-a-judge/resumo_avaliacoes.csv` | Columns `media`, `pct_gte3`, `n1_inv` |
| Table 4: Δ vs teacher, 95% CI, verdict | `results/legal/llm-as-a-judge/resumo_bayesiana_pares.csv` | Rows `prof,<protocol>`: `diferenca_media`, `ic_inf`, `ic_sup`, `classificacao` |
| "C and D1 trail the LoRA protocols by 0.20–0.30"; "at most 0.09 below their teacher" | Same file | Rows `<LoRA protocol>,c`, `<LoRA protocol>,d1`, `prof,<LoRA protocol>` |
| "B would be equivalent to the teacher only under a margin of 0.09" | Same file | Column `rope_minima` of the row `prof,b` (0.0933) |
| "Restricted to valid outputs, C still trails B by 0.17" | — | Needs the per-document judge grades, which are not distributed (they are stored with the model outputs) |

## Limitations

| In the paper | File | Where |
|---|---|---|
| Halving or doubling the calibrated margin reverses no verdict in Table 3 | `results/<setting>/bayesiana/bayes_*_sensibilidade_rope.csv` | Verdict counts at 0.5×, 1× and 2× the margin; recomputed by `scripts/reproduce_contrasts.py` |
| Best checkpoint before the full-fine-tuning stage in L→F protocols | — | Training logs (`training_metrics.jsonl`) are not distributed; rerunning `04_treinar_<id>.yaml` regenerates them |

## Not in this repository

- **Charts and frequentist statistics.** The full pipeline output is attached to the release as
  `results_v0_full.zip`:
  - every chart;
  - the frequentist statistics in `estatisticas/`;
  - `analise_bayesiana.md`;
  - the remaining tables in `graficos/`.

  Read its `NOTE_FULL_SNAPSHOT.md` first.
- **Document texts, model outputs (extracted JSON) and per-document judge grades.** These are not distributed.
