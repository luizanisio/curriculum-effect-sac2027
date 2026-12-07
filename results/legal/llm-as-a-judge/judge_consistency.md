# LLM-as-a-Judge: consistency across repeated rounds

Source of the agreement values reported in Section 3.5 of the paper ("Three repeated rounds of the
same judge on a calibration sample (31 decisions, three systems, 93 items) agree with Light's
κ = 0.85 [0.79; 0.89] ... with unweighted Fleiss' κ = 0.71 as a conservative floor").

**What was measured.** The same judge (GPT-5, `gpt-5-2025-08-07`, medium reasoning, rubric in
`experiments/legal/dados/prompt_juiz_llm.txt`) rated the same items in three independent rounds.
The three rounds play the role of three raters, so the agreement between them measures the
judge's self-consistency. **No human raters are involved.**

**Sample.**
- 70 legal decisions; for each, the outputs of three extractors: the 7B model, the 235B teacher,
  and GPT-5 used as an extractor. GPT-5 as an extractor is not part of the protocol grid; it only
  adds variety to the calibration sample.
- Items whose rating failed in any round (error, unparsable JSON or missing grade) were dropped
  for all three extractors, to keep the comparison strictly paired. 31 decisions remained, giving
  31 × 3 = 93 items.

| Metric | Value |
|---|---|
| Items (decision × extractor) | 93 |
| Raters (judge rounds) | 3 |
| **Light's κ** (mean of pairwise quadratic-weighted Cohen's κ) | **0.8471** [95% CI 0.7908; 0.8933] |
| Fleiss' κ (unweighted, conservative floor) | 0.7145 |
| Observed weighted agreement P_o | 0.9793 |
| Exact agreement | 72.0% |
| Items whose ratings differ by at most 1 point | 100% |

| Pair of rounds | Weighted Cohen's κ | Exact agreement |
|---|---|---|
| 1 × 2 | 0.8579 | 82.80% |
| 1 × 3 | 0.8579 | 82.80% |
| 2 × 3 | 0.8255 | 78.49% |

**Scope.**
- These rounds only support the use of a single judge pass per protocol.
- The equivalence margin used for the judge in the paper (0.03 on the 1–4 scale) is **not**
  derived from these rounds. It comes from the judge's ratings of the three replicas D1, D1a and
  D1b, as for the automatic metrics (see `RESUMO_AVALIACAO_LLM.md`, section 3).
- Values were computed with `sklearn.metrics.cohen_kappa_score` (pairwise, quadratic weights)
  and `statsmodels` (Fleiss).
