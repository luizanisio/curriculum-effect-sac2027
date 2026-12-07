# Results Directory

This directory holds the aggregated results behind the numbers reported in the paper, one folder per setting:
`legal/` (SUMMA), `biomedical/` (PubMed 20k RCT) and `clinical/` (SemClinBr). They are the outputs of
`python -m lbds comparar` with the `06_compara_*.yaml` configurations of each setting (in `experiments/<setting>/`),
plus the setting-specific evaluations (`07_*`, `08_*`).

> **⚠️ Important Notice regarding Data Availability:**
> No document text is distributed here: no court decision, abstract or clinical note, and no extracted JSON.
> Per-document information is limited to document IDs and numeric scores.
> - **Legal (SUMMA):** the texts can be fetched from the STJ Open Data Portal (see the main README).
> - **Biomedical (PubMed 20k RCT):** the dataset is public.
> - **Clinical (SemClinBr):** the corpus is under a qualified-access license, and only aggregated metrics and note IDs
>   are released.

---

## Start here

| If you want to… | Open |
|---|---|
| See the key contrasts of the paper (Table 3) in one file | [`key_contrasts.csv`](key_contrasts.csv) |
| Trace a number of the paper to its file | [`../PAPER_TO_FILES.md`](../PAPER_TO_FILES.md) |
| Recompute the contrasts on your machine (CPU, about a minute) | `python scripts/reproduce_contrasts.py` |
| See what the pipeline produces (heatmaps, forest plots, boxplots, cost and loss curves) | [`GALLERY.md`](GALLERY.md) |
| Get every chart and report of the paper's version | `results_v0_full.zip`, attached to the GitHub release (read its `NOTE_FULL_SNAPSHOT.md`) |

This folder keeps every number behind the paper and a curated set of charts. File names are the ones written by
`lb-ds`, so the output of a rerun can be compared file by file.

---

## Directory Structure

### Root
- **`key_contrasts.csv`**: the 39 cells of Table 3, with verdict, mean difference, 95% credible interval and the
  three posterior probabilities, written by `scripts/reproduce_contrasts.py --write`.
- **`GALLERY.md`**: one example of each chart type and the heatmaps of the reference cells.
- **`INFORMACOES_TREINAMENTO.md`**: implementation notes for the stages, adapter merging, effective batch size, test
  sets and filters, difficulty bands and ROPE values, per setting.
- **`RESUMO_EXPERIMENTOS.md`**: hyperparameters of every protocol, generated from the `04_treinar_*.yaml` files.

### Per setting (`legal/`, `biomedical/`, `clinical/`)
- **`comparacao_<corpus>(todos).csv.gz`**: per-document scores, one row per test document (ID only) and one column per
  model × target × metric × P/R/F1. Read it with `pandas.read_csv(..., compression="gzip")`.
- **`comparacao_<corpus>(todos).estatisticas.csv`**: descriptive statistics of the same columns.
- **`relatorio_analise.md`**: overview of the comparison: models, metrics, means per protocol and target.
- **`RESUMO_EXTRACOES.md`**: extraction summary per protocol, including the share of outputs without valid JSON
  (`% Erro`).
- **`bayesiana/`**: Bayesian paired comparisons, for every contrast set and every cell (target × metric):
  - `bayes_<set>_<target>_<metric>.csv`: one row per ordered pair of protocols;
  - `bayes_<set>_<target>_<metric>_sensibilidade_rope.csv`: verdict counts with the margin halved, as calibrated,
    and doubled;
  - heatmaps of the reference cell (`*_heatmap.png`) and one forest plot (`*_diferencas.png`).
- **`calibracao_rope/`**: calibration of the ROPE on the replicas D1, D1a and D1b (output of `06_compara_d1ab.yaml`):
  - `estatisticas/00_rope_sugerido.md`: suggested margin per target;
  - `bayesiana/bayes_replicas_d1_*.csv`: replica contrasts, with the `rope_minima` column, and one heatmap.
  - In the legal setting, the report comes from a confirmation run of the calibration. It yields the same margins used
    in the paper, and all replica pairs come out equivalent.
- **`graficos/`**: the tables cited in the paper and the charts of the gallery:
  - cost versus quality up to the best checkpoint (`custo_f1_<metric>_<target>.md`: instances, tokens, validation
    loss);
  - boxplot of the reference cell (`.png` and its data table `.md`);
  - in the biomedical setting, the `title` field (`boxplot_ROUGEL_title_F1.md`);
  - validation loss curves (`treinamento_eval_loss_vs_instancias.png`).

### Legal setting only (`legal/llm-as-a-judge/`)
- **`RESUMO_AVALIACAO_LLM.md`**: report of the reference-free LLM-as-a-Judge (GPT-5, Likert 1–4) on the 14 judged
  systems, with the Likert margin calibrated on the judge's ratings of D1, D1a and D1b (0.0314, as in the paper; see
  *Note on the LLM-as-a-Judge margin* in the main README).
- **`resumo_avaliacoes.csv`**: mean, share of grades ≥ 3, and invalid outputs per system (columns `media`, `pct_gte3`,
  `n1_inv`; `N1 (inv.)` in the report).
- **`resumo_bayesiana_pares.csv`**: Bayesian contrasts between judged systems (same columns as the `bayes_*.csv` files);
  `resumo_bayesiana_sensibilidade_rope.csv` and `resumo_bayesiana_sintese.csv` summarise them.
- **`judge_consistency.md`**: agreement between three repeated rounds of the **same judge (GPT-5)** on a calibration
  sample of 31 decisions × 3 systems (Light's κ 0.85, Fleiss' κ 0.71). These are not human ratings.
- **`avaliacao_llm_heatmap.png`**, **`avaliacao_llm_diferencas.png`**: heatmap and forest plot of the judged systems.

### Clinical setting only (`clinical/`)
- **`ner/`**: entity-level NER metrics per protocol, label and difficulty band, under several matching criteria
  (strict, lenient, flexible, relaxed, span). `metricas_ner.parquet` holds the per-note metrics (note IDs and numbers
  only).
- **`avaliacao_ner/comparacao_baseline.*`**: external reference against the published ClinicalNERpt models
  (BioBERTpt), on the same 197 test notes and the six categories they cover.

### Only in the full snapshot (`results_v0_full.zip`)
- the remaining charts (boxplots, cost and loss curves for every field and metric, token and timing charts);
- the frequentist complement (`estatisticas/`: Friedman, Wilcoxon + Holm, Nemenyi), which the paper does not use;
- the `analise_bayesiana.md` reports, whose template paragraphs on a "Likert ROPE calibrated by human experts" do not
  apply to this study (see the note inside the archive).

---

## Reading the files

**Protocol labels.**
- Protocols appear in upper case (`B16`, `D17`) or inside the model label (`Qwen7B(d17)`, `Qwen1.5B(d17)`).
- `A` is the untrained model, and the teacher appears as `prof` in the legal setting.
- Some files also list `B16R8` (LoRA 16-bit with rank 8), an auxiliary run outside the 28-protocol grid that is not
  discussed in the paper.

**Contrast sets.** The prefix of each Bayesian file names its pre-specified contrast set:

| Set | File prefix | Protocols |
|---|---|---|
| Q1 | `q1_ajuste_fino` | A, B, C |
| Q2a | `q2a_cl_controlado` | B16, D16, D17, D18 |
| Q2b | `q2b_cl_puro` | B, D7, D8, D13, D14 |
| Q2c | `q2c_granularidade` | D3, D4, D11, D12 |
| Q3a | `q3a_direcao_com_cl` | D1, D2, D3, D4 |
| Q3b | `q3b_direcao_sem_cl` | B, C, D5, D6 |
| Q4a | `q4a_decomposicao` | B, C, D1, D5, D7 |
| Q4b | `q4b_unfreeze` | B, C, D19, D20 |
| Q5 | `q5_anti_curriculo` | B, D7, D8, D9, D10 |
| Q6a | `q6a_fusao` | B, C, B16, D17, D21, D22, D23 |
| Q6b | `q6b_fusao_granular` | B, C, D12, D24, D25 |
| Q6c | `q6c_transicao_regime` | B, C, D13, D14, D15 |

`panorama_geral` is a descriptive overview of all protocols and does not support causal claims.

**Targets.** In the files, the target appears in the name (`global` stands for `(global)`):

| Setting | Composite target | Atomic target | Reference cell |
|---|---|---|---|
| Legal | `Likert` (six critical fields) | `MetaDados` | BERTScore on `Likert` |
| Biomedical | `Sentencas` (five rhetorical sections) | `MetaDados` | ROUGE-L on `(global)` |
| Clinical | `Relacoes` | `Entidades` | ROUGE-L on `(global)` |

In the legal files, `Likert` names the composite block of fields that the judge evaluates. It is not a judge score.

**Columns of the Bayesian CSVs:**

| # | Column | Meaning |
|---|---|---|
| 1, 2 | `linha`, `coluna` | protocols compared (difference = row − column) |
| 4 | `rope` | margin of practical equivalence used |
| 8–10 | `x_melhor`, `empate`, `y_melhor` | documents where the row wins, ties or loses |
| 11 | `diferenca_media` | mean paired difference |
| 14, 15 | `ic_inf`, `ic_sup` | 95% credible interval |
| 16, 17 | `media_linha`, `media_coluna` | mean score of each protocol |
| 18 | `rope_minima` | smallest margin under which the pair would be equivalent |
| 19 | `classificacao` | verdict at 0.95: `superior`, `equivalente`, `inferior` or `incerto` (inconclusive) |

Each pair appears twice (A×B and B×A).

**Calibrated margins used in the paper:**

| Setting | Target margins |
|---|---|
| Legal | `Likert` 0.0153, `MetaDados` 0.0179 |
| Biomedical | `(global)` 0.0030, `Sentencas` 0.0022, `MetaDados` 0.0058 |
| Clinical | `(global)` 0.0188, `Relacoes` 0.0401, `Entidades` 0.0162 |
