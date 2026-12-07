# ROPE Calibration Suggestion

Batch marked as **calibration** (`estatistica.calibracao_rope: true`): the protocols compared here are replicas of the same training regime and the same data, so any difference between them is noise — not effect.

**Suggested ROPE (global): `0.0401`** — the largest value across fields, used as a fallback for fields not listed in `rope_por_campo`.

## Suggested value per field

| Field | Most demanding pair | \|Δ\| | posterior sd | Suggested ROPE |
|---|---|---|---|---|
| (global) | D1 × D1a | 0.0049 | 0.0083 | `0.0188` |
| Entidades | D1 × D1a | 0.0033 | 0.0075 | `0.0162` |
| Relacoes | D1a × D1b | 0.0189 | 0.0128 | `0.0401` |

## How the value is computed

The Bayesian layer does **not** compare the observed Δ against the ROPE. For each pair of protocols it builds the posterior of the *mean difference* via `baycomp.CorrelatedTTest` (Benavoli et al., 2017):

```
δ ~ t(Δ, s², n-1),   s² = var(d) · (1/n + 1/(n-1))
```

where `d` are the per-document paired differences, `Δ = mean(d)`, and the factor `(1/n + 1/(n-1))` is the Nadeau-Bengio correction the package applies with `runs=1`. The `equivalent` classification requires the posterior **mass** inside the ROPE to reach the threshold:

```
P(-R < δ < R) >= threshold
```

### Why the largest observed |Δ| is not a usable ROPE

Pinning `R = max|Δ|` — what the previous version of this report suggested — centres the posterior of the most discrepant pair **exactly on the boundary** of the interval. Half of the mass falls outside and `P(equivalence) ≈ 0.50`, below any useful threshold. Worse, this **does not improve with more data**: the posterior merely narrows around the boundary. The calibration batch, run with the very ROPE it suggested, failed by construction — every pair came out `uncertain`.

### The rule in use

For each field, the suggested ROPE is the **smallest `R` that suffices for every replica pair of that field**:

```
ROPE(field) = min { R : P(-R < δ < R) >= threshold for EVERY replica pair }
```

The value is rounded **up** at the 4th decimal — the same precision used in the YAML transcription — so that the copied number preserves the guarantee.

Since the condition is monotonic in `R`, the value is set by the most demanding pair and solved numerically (Brent) over the Student t. In approximate form, `R ≈ |Δ| + t_{0.95} · s` for that pair: the Δ observed between replicas **plus** the uncertainty margin on that very Δ. The threshold in use is `0.95` (`estatistica.limiar`).

The practical consequence is self-consistency: re-running this same batch with the suggested ROPE yields, by construction, equivalence for 100% of the replica pairs. That is the calibration sanity check — if it fails, the calibration is not valid.

### Why the ROPE is per field

The dominant term is `t · s`, and `s` (the measurement noise) is **stable within a field** across replica pairs, yet genuinely different across fields: fields with scores compressed near 1.0 have a more dispersed per-document distribution and a larger `s`. The `posterior sd` column above makes this auditable. A single ROPE would force every field to the worst field's value, wasting power on the others — hence `rope_por_campo`.

## Suggested YAML configuration

Copy and paste the block below into the `estatistica` section of the YAML used to compare distinct protocols:

```yaml
metricas_automaticas:
    rope: 0.0401
    rope_por_campo:
      (global): 0.0188
      Entidades: 0.0162
      Relacoes: 0.0401
    campos:
      - "(global)"
      - "Entidades"
      - "Relacoes"
    metricas:
      - rouge_2
      - rouge_l
```

## Caveats

- **Do not report this ROPE as a result of this same batch.** Calibrating and testing on the same data is circular; here the batch only serves as a sanity check. The value is meant to be transcribed into the YAMLs that compare **distinct** protocols.
- **The `|Δ|` term is noisy with few replicas.** With 3 replicas there are only 3 pairs, and the largest is the maximum of three uncertain observations. More replicas shrink this term and tighten the ROPE.
- **The ROPE inherits the evaluation noise.** `s` falls with 1/sqrt(n): enlarging the test set (here n = 197 documents) lowers the ROPE without touching training.
- **This is the automatic-metric ROPE.** The Likert ROPE remains hand-registered in `rope_likert`, calibrated from the divergence between human specialists.
