# Decomposing the Curriculum Effect in LLM Fine-Tuning [:link:](https://doi.org/XXXXXXX.XXXXXXX)

## SAC 2027

> Replication package for the paper published at **SAC 2027**, the *42nd ACM/SIGAPP Symposium on Applied Computing*.

The **ACM/SIGAPP Symposium on Applied Computing (SAC)** gathers researchers and practitioners in applied computing.
The 2027 edition takes place in **Gwangju, South Korea, on April 5–9, 2027**. More information at
[sigapp.org/conferences/sac/sac2027](https://www.sigapp.org/conferences/sac/sac2027/).

📓 **Paper:** [Decomposing the Curriculum Effect in LLM Fine-Tuning: A Controlled Study of Progressive Strategies Across Domains and Languages](https://doi.org/XXXXXXX.XXXXXXX) (to appear)

> **Frozen version.** This repository holds the configurations and the aggregated results of the version of the
> experiment reported in the paper. The code is the [`lb-ds`](https://github.com/luizanisio/lb-ds) package (PyPI:
> `lb-ds`). The research continues as part of the first author's master's dissertation at PPGIa/PUCPR, and ongoing
> development happens at [github.com/luizanisio/llms](https://github.com/luizanisio/llms).

---

## Abstract

Curriculum Learning (CL) and Progressive Training (PT) have been proposed to improve the fine-tuning of large
language models (LLMs), but the contributions of ordering, segmentation and stage boundaries are rarely separated.
We propose a framework that combines CL (difficulty-based ordering) and PT (capacity scaling between LoRA and full
fine-tuning) and evaluate it with a grid of 28 protocols, including negative controls, run in three settings of
multi-field structured extraction: Brazilian legal decisions, clinical trial abstracts and clinical notes. Using a
Bayesian paired comparison with regions of practical equivalence calibrated on replicas, the results indicate that
fine-tuning improves over the untrained model in all settings, but difficulty-based ordering adds no measurable gain
once segmentation is controlled. Curricula that start with full fine-tuning were among the weakest protocols, and no
boundary cost was observed, with real or virtual boundaries. The largest differences were associated with the
adaptation regime and its precision rather than with the curriculum. In the legal setting, a reference-free
LLM-as-a-Judge placed the 7B LoRA models at most 0.09 below their 235B teacher on a four-point Likert scale, with one
anti-curriculum equivalent to the teacher; among the judged protocols, no easy-to-hard curriculum improved on direct
LoRA.

---

## Overview

What is usually called the *curriculum effect* mixes at least three components: the **ordering** of examples by
difficulty, the **segmentation** of training into stages, and the **boundary** between stages (the optimisation
discontinuity when one stage ends and the next begins). The paper proposes a progressive fine-tuning framework in
which a training protocol is a sequence of stages, each declaring its data subset, adaptation regime (LoRA/QLoRA, full
fine-tuning or full fine-tuning with frozen blocks), number of epochs and boundary type (real or virtual). These
factors are combined in a grid of **28 protocols** with negative controls, which are compared in **12 pre-specified
contrast sets (104 pairwise contrasts)**.

The same grid runs in three settings:

| Setting | Corpus | Language | Reference | Target model |
|---|---|---|---|---|
| Legal | SUMMA: appellate decisions of the Brazilian Superior Court of Justice (STJ) | Portuguese | Teacher-generated (Qwen3-235B) | Qwen2.5-7B-Instruct |
| Biomedical | PubMed 20k RCT | English | Human (author-labelled) | Qwen2.5-1.5B-Instruct |
| Clinical | SemClinBr | Portuguese | Human (expert annotation) | Qwen2.5-7B-Instruct |

Protocols are compared with a Bayesian correlated *t*-test on per-document paired differences. Its region of practical
equivalence (ROPE) is calibrated per target, metric and setting as the smallest margin under which three replicas of
the same protocol (D1, D1a, D1b: identical configuration, seed included) come out equivalent. In the legal setting,
quality is also assessed reference-free by an LLM-as-a-Judge (GPT-5, four-point Likert rubric).

---

## Repository Structure

- **`experiments/<setting>/`** (`legal`, `biomedical`, `clinical`): one folder per setting, mirroring the working
  folder of the experiment, so that every configuration runs as is with `lb-ds` from inside it:
  - numbered configurations for each step (see [Usage](#usage-experiment-walkthrough)): one `04_treinar_<id>.yaml`
    and one `05_extracao_<id>_teste.yaml` for each of the 28 protocols and the two replicas;
  - `dados/`: the extraction prompt and the train/validation/test splits (document IDs, fold, difficulty band and
    the random blocks of D18; no text);
  - setting-specific scripts (data preparation, LLM-as-a-Judge, NER metrics).
- **`results/<setting>/`**: aggregated results of the paper. ROPE calibration on the replicas, Bayesian contrasts with the ROPE sensitivity, statistics,
  charts, per-document scores (IDs and scores only, `.csv.gz`), invalid-JSON rates, cost to the best checkpoint,
  LLM-as-a-Judge summaries (legal) and NER metrics (clinical). File names follow the pipeline, in Portuguese.
  `results/RESUMO_EXPERIMENTOS.md` and `results/INFORMACOES_TREINAMENTO.md` describe the hyperparameters of each
  protocol.
- **`environment/`**: `pip freeze` of the three environments used.
- **`figures/`**: pipeline figure of the paper (PNG, PDF and its HTML source).

---

## Pipeline

![Experimental pipeline](figures/figure1_pipeline.png)
  > *Figure: the same grid of 28 protocols is run in three settings; training data are ranked by a difficulty proxy
  > from the untrained model, each contrast varies one factor (ordering, capacity or boundary), and protocols are
  > compared pairwise with a Bayesian test whose equivalence margin is calibrated on replicas.*

---

## Experimental Setup

| Component | Specification |
|---|---|
| Code | [`lb-ds`](https://github.com/luizanisio/lb-ds) (`pip install lb-ds==X.Y.Z`) |
| Training and inference GPUs | NVIDIA H100 (PUCPR HPC cluster) and NVIDIA H200 |
| Fine-tuning | Hugging Face Transformers + PEFT + TRL (`SFTTrainer`); AdamW-8bit, cosine schedule, effective batch 16, seed 3407, loss on responses only |
| Inference | vLLM, temperature 0.01, up to 20 retries on invalid JSON |
| Serving precision | 4-bit (bitsandbytes NF4) for the 7B models; 16-bit for the 1.5B model |
| Main packages | `torch` 2.10.0+cu128, `transformers` 4.57.6, `peft` 0.19.1, `trl` 1.7.0, `bitsandbytes` 0.49.2, `vllm` 0.18.1, `bert-score` 0.3.13, `sentence-transformers` 5.6.0 |
| Exact environments | `environment/freeze_hpc_h100_pucpr.txt`, `environment/freeze_rhos_h200.txt`, `environment/freeze_rtx3060.txt` |

---

## Models

- **Qwen2.5-7B-Instruct**: student model in the legal and clinical settings.
- **Qwen2.5-1.5B-Instruct**: student model in the biomedical setting.
- **Qwen3-235B-A22B-Instruct-2507**: teacher that generates the reference of the legal setting, accessed through an API
  with zero data retention.
- **GPT-5** (`gpt-5-2025-08-07`, medium reasoning): reference-free LLM-as-a-Judge in the legal setting, outside the
  Qwen family of the evaluated models.
- **`stjiris/bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1`**: legal-domain encoder for BERTScore and SBERT in the
  legal setting, from the [IRIS project](https://huggingface.co/stjiris) of the Supreme Court of Justice of Portugal
  (*Supremo Tribunal de Justiça*, Portugal — distinct from the Brazilian STJ whose decisions form the legal corpus).

---

## Datasets

No document text is stored in this repository.

### Legal (SUMMA)

19,712 public appellate decisions of the Brazilian Superior Court of Justice (*Superior Tribunal de Justiça* — STJ,
Brazil; 2022–2024), selected with a cosine-distance diversity filter and stratified by rapporteur, branch of law and
procedural class: 13,788 / 1,976 / 3,948 for training / validation / test, with 16 hierarchical fields in a single JSON.

The full texts are fetched from the
[Brazilian STJ Open Data Portal](https://dadosabertos.web.stj.jus.br/group/jurisprudencia), using the list of selected
documents in `experiments/legal/dados/filtro_documentos_experimento_summa.csv`:

```bash
cd experiments/legal
python util_ckan.py --config 01_extracao.yaml          # downloads and joins the decisions
python util_ckan.py --config 01_extracao.yaml --view   # only shows the generated parquet
```

The split, with document IDs, fold and difficulty band, is in `experiments/legal/dados/divisao_Qwen235b_Qwen7b*.csv`.

### Biomedical (PubMed 20k RCT)

19,995 abstracts from [PubMed 20k RCT](https://github.com/Franck-Dernoncourt/pubmed-rct), whose sentences are labelled
by their authors with rhetorical roles, enriched with title, journal, date and keywords from the NCBI API and rebuilt
deterministically (`experiments/biomedical/util_pubmed.py`). Official splits: 14,996 / 2,499 / 2,500.

### Clinical (SemClinBr)

997 Portuguese clinical notes with 65k entities over UMLS semantic types and 11k relations: 697 / 103 / 197 notes for
training / validation / test. **SemClinBr is under a qualified-access license; this repository releases
configurations, note IDs of the split and aggregated metrics, never text.** Researchers with access to the corpus can
rebuild the dataset with `experiments/clinical/util_semclinbr.py`.

---

## Training Protocols

All protocols run under a fixed training budget. Stages: L = LoRA/QLoRA stage, F = full fine-tuning stage.
Ordering: ↑ easy-to-hard, ↓ hard-to-easy, ∼ random blocks, – none. Boundary: *real* resets the optimiser and the
schedule; *virtual* keeps one trajectory.

| Group | Protocols |
|---|---|
| Direct baselines | B (L, 4-bit), B16 (L, 16-bit), C (F) |
| Curriculum without capacity scaling | D7 (L→L→L→L ↑ disjoint), D8 (L→L→L ↑ cumulative), D13 (F→F→F→F ↑), D17 (L→L→L→L ↑, 16-bit), D21 (fused mirror of D17, virtual boundary) |
| Capacity scaling without curriculum | D5 (F→L swap), D6 (L→F swap), D20 (progressive unfreezing), D23 (gating) |
| Curriculum with capacity scaling | D1, D2, D3, D4 (swap, disjoint/cumulative), D11, D12 (granular), D14, D15 (LoRA warm-up), D19 (unfreeze), D22 (gating), D24, D25 (fused granular) |
| Negative controls | D9, D10 (anti-curriculum), D16 (unordered stages), D18 (random blocks) |
| Replicas (ROPE calibration) | D1a, D1b (same configuration and seed as D1) |

The full grid (stages, pacing, capacity mechanism, boundary and precision) is in Table 1 of the paper.
Hyperparameters by protocol are in `results/RESUMO_EXPERIMENTOS.md`, and each protocol has its own
`04_treinar_<id>.yaml` in each setting folder.

The comparison configurations (`06_compara_todos.yaml`) and the results also list `B16R8` (LoRA 16-bit with rank 8),
an auxiliary run outside the grid that is not discussed in the paper. Its training and inference configurations are
not included; remove its entry from `06_compara_todos.yaml` to run the comparison without it.

---

## Usage: Experiment Walkthrough

Install the code with `pip install lb-ds==X.Y.Z` and run the commands from inside each setting folder
(`experiments/<setting>/`).

### 1. Data and reference
- `01_extracao.yaml` (legal): builds the dataset (see [Datasets](#datasets)).
- `02_*.yaml`: generates the teacher reference (legal: `02_summa_235b.yaml`) and the untrained-model baseline A
  (`02_summa_7b_hpc.yaml`, `02_pubmed_rct_1_5b.yaml`, `02_semclinbr_7b.yaml`):
  `python -m lbds extrair <02_file>.yaml`.

### 2. Difficulty split
- `03_compara_*_full.yaml`: compares the untrained model with the reference to compute the difficulty proxy
  (`python -m lbds comparar <03_file>.yaml`).
- `gerar_divisao_blocos_d18.py`: builds the random-block partition used by D18.

### 3. Training
```bash
python -m lbds treinar --datasets 04_treinar_d1.yaml   # dry run: instances and filters per stage
python -m lbds treinar --treinar 04_treinar_d1.yaml    # trains the protocol
```

### 4. Inference on the test set
```bash
python -m lbds extrair 05_extracao_d1_teste.yaml
```

### 5. Comparison of protocols
```bash
python -m lbds comparar 06_compara_d1ab.yaml                   # ROPE calibration on D1, D1a, D1b
python -m lbds comparar 06_compara_d1ab.yaml --estatisticas
python -m lbds comparar 06_compara_todos.yaml                  # 12 contrast sets
python -m lbds comparar 06_compara_todos.yaml --estatisticas
```
The calibrated margins are transcribed from `00_rope_sugerido.md` into `06_compara_todos.yaml` (`rope_por_campo`).

### 6. Setting-specific evaluation
- **Legal, LLM-as-a-Judge:** `07_avaliacao_llm.py`, restricted to the systems judged in the paper (rubric in
  `dados/prompt_juiz_llm.txt`):
  ```bash
  python 07_avaliacao_llm.py --protocolos d1 --tokens   # estimates the cost first
  python 07_avaliacao_llm.py --protocolos d1 d1a d1b    # evaluates (resumes if interrupted)
  python 07_avaliacao_llm.py --resumo                   # summary with the Likert margin calibrated on the replicas
  ```
- **Clinical, NER metrics and external baseline:**
  ```bash
  python 07_avaliar_ner.py --config 07_avaliar_ner.yaml
  python 08_baseline_clinicalnerpt.py --config 08_baseline_clinicalnerpt.yaml
  ```

---

## Research Questions

| RQ | Question | Contrast sets |
|----|----------|---------------|
| **Q1** | Does fine-tuning surpass the untrained model? | Q1 |
| **Q2** | Does difficulty-based curriculum surpass direct fine-tuning and, when segmentation is controlled for, does the gain persist? | Q2a, Q2b, Q2c |
| **Q3** | Does the direction of capacity scaling matter? | Q3a, Q3b |
| **Q4** | Does the gain come from the curriculum, from scaling, or from the combination? | Q4a, Q4b |
| **Q5** | Does the order of the curriculum matter, or is it sufficient to train in stages? | Q5 |
| **Q6** | What is the cost of the boundary between stages, and does it disappear when the boundary is virtual? | Q6a, Q6b, Q6c |

---

## Results

> Full results are presented in the paper. The aggregated outputs behind every number are in `results/`
> (see [`results/README.md`](results/README.md) for a guide to the files).

The LLM-as-a-Judge was applied, for cost reasons, to the 14 systems reported in the paper: the teacher, the untrained
model (A), B, C, D1, and the LoRA protocols D7–D10, D16–D18, D21 and D24, selected among those with the best automatic
metrics. Its summaries are in `results/legal/llm-as-a-judge/`, and the agreement between three repeated rounds of
the judge, reported in the paper, is in `results/legal/llm-as-a-judge/judge_consistency.md`.

### Note on the LLM-as-a-Judge margin

The files in `results/legal/llm-as-a-judge/` keep the Likert margin used in the paper, 0.0314 (reported as 0.03).
- One of the three replicas behind it (D1b) had been judged on an inference produced before D1b was retrained.
- Judging D1b again on the retrained model gives 0.0307, and no verdict, mean or difference of the 14 judged systems
  changes.
- Later work based on this research, such as the dissertation and the `llms` repository, uses 0.0307.

---

## Citation

If you use this code or these results in your research, please cite:

```
@inproceedings{batitucci-etal-2027-decomposing,
    title = "Decomposing the Curriculum Effect in {LLM} Fine-Tuning: A Controlled Study of Progressive Strategies Across Domains and Languages",
    author = "Batitucci, Luiz An{\'i}sio Vieira  and
      Paraiso, Emerson Cabrera  and
      Barddal, Jean Paul",
    booktitle = "Proceedings of the 42nd ACM/SIGAPP Symposium on Applied Computing (SAC '27)",
    month = apr,
    year = "2027",
    address = "Gwangju, Republic of Korea",
    publisher = "Association for Computing Machinery",
    doi = "XXXXXXX.XXXXXXX"
}
```

---

## License

- **Code and configurations** (`experiments/`, `environment/`): **MIT License**, see [LICENSE](LICENSE). The goal is
  to encourage research and to allow the experiment to be replicated in whole or in part.
- **Results and documentation** (`results/`, `figures/` and this README):
  [**CC BY 4.0**](https://creativecommons.org/licenses/by/4.0/). Please cite the paper when reusing them.

Data remain under the terms of their sources:
- legal decisions: [Brazilian STJ Open Data Portal](https://dadosabertos.web.stj.jus.br);
- [PubMed 20k RCT](https://github.com/Franck-Dernoncourt/pubmed-rct): the terms of the original dataset;
- SemClinBr: qualified-access license; no text from the corpus is distributed here.

---

This work is part of the first author's master's research at the Graduate Program in Informatics (PPGIa) of the
**Pontifícia Universidade Católica do Paraná (PUCPR)**, which continues in the dissertation.

## Acknowledgements

The authors thank the **Superior Tribunal de Justiça (STJ, Brazil)** for making judicial decisions and metadata publicly
available through its [Open Data Portal](https://dadosabertos.web.stj.jus.br/group/jurisprudencia).

The authors acknowledge the **Coordenação de Aperfeiçoamento de Pessoal de Nível Superior -- Brasil (CAPES)** for its
role in fostering graduate education and scientific research in Brazil.

The authors also acknowledge the **Pontifícia Universidade Católica do Paraná (PUCPR)** for the academic environment and
institutional support that enabled this research. Finally, the authors acknowledge **Financiadora de Estudos e Projetos
(Finep)**, grant FINEP ProInfra 2021 Ref: 259/2022.
