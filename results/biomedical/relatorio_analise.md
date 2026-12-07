# Comparação Professor vs Modelos

**Data de geração:** 25/09/2026 09:38

---
<!-- SECTION: OVERVIEW -->
## 📋 Visão Geral

**Experimento:** Comparação Professor vs Modelos

**Objetivo:** Análise comparativa configurada via YAML.

**Escopo da análise:**
- **Origem:** `id`
- **Destinos:** 31 modelos/abordagens
  - `Professor`
  - `Qwen1.5B`
  - `Qwen1.5B(b)`
  - `Qwen1.5B(b16)`
  - `Qwen1.5B(b16r8)`
  - `Qwen1.5B(c)`
  - `Qwen1.5B(d1)`
  - `Qwen1.5B(d2)`
  - `Qwen1.5B(d3)`
  - `Qwen1.5B(d4)`
  - `Qwen1.5B(d5)`
  - `Qwen1.5B(d6)`
  - `Qwen1.5B(d7)`
  - `Qwen1.5B(d8)`
  - `Qwen1.5B(d9)`
  - `Qwen1.5B(d10)`
  - `Qwen1.5B(d11)`
  - `Qwen1.5B(d12)`
  - `Qwen1.5B(d13)`
  - `Qwen1.5B(d14)`
  - `Qwen1.5B(d15)`
  - `Qwen1.5B(d16)`
  - `Qwen1.5B(d17)`
  - `Qwen1.5B(d18)`
  - `Qwen1.5B(d19)`
  - `Qwen1.5B(d20)`
  - `Qwen1.5B(d21)`
  - `Qwen1.5B(d22)`
  - `Qwen1.5B(d23)`
  - `Qwen1.5B(d24)`
  - `Qwen1.5B(d25)`
- **Documentos analisados:** 2500
- **Campos comparados:** 11
  - `title`
  - `publication`
  - `journal`
  - `keywords`
  - `background`
  - `objective`
  - `methods`
  - `results`
  - `conclusions`
  - `Sentencas`
  - ... e mais 1

---

<!-- /SECTION: OVERVIEW -->
<!-- SECTION: CONFIG -->
## ⚙️ Configuração da Análise

### Configurações Ativas
- **Padronizar Símbolos:** True
- **Stemmer ROUGE:** True

### Métricas Utilizadas

**Filosofia de seleção:**
1. **BERTScore** → Similaridade semântica profunda (textos longos)
2. **ROUGE-L** → Sequências estruturadas (ordem importa)
3. **ROUGE-2** → Precisão de bigramas (fraseamento técnico)
4. **ROUGE-1** → Termos individuais (palavras-chave)
5. **Levenshtein** → Distância de edição (textos curtos exatos)

### Distribuição de Métricas por Campo

| Campo | Métricas |
|-------|----------|
| `MetaDados` | ROUGE-L |
| `Sentencas` | ROUGE-L |
| `background` | ROUGE-L |
| `conclusions` | ROUGE-L |
| `journal` | ROUGE-L, ROUGE-2, Levenshtein |
| `keywords` | ROUGE-L, ROUGE-2 |
| `methods` | ROUGE-L |
| `objective` | ROUGE-L |
| `publication` | ROUGE-L, ROUGE-2, Levenshtein |
| `results` | ROUGE-L |
| `title` | ROUGE-L, ROUGE-2 |

### Modelos Utilizados nas Métricas

| Métrica | Alias | Modelo |
|---|---|---|
| `sbert_pequeno` | `MiniLM` | `paraphrase-multilingual-MiniLM-L12-v2` |
| `sbert_medio` | `MPNet` | `paraphrase-multilingual-mpnet-base-v2` |
| `sbert_grande` | `E5-Large` | `intfloat/multilingual-e5-large` |
| `bertscore` | `mBERT` | `bert-base-multilingual-cased` |

**Campos especiais:**
- `(global)`: Visão geral do documento completo
- `(estrutura)`: Acurácia estrutural (campos presentes/ausentes)

---

<!-- /SECTION: CONFIG -->
<!-- SECTION: RESULTS -->
## 📊 Resultados Principais

### 🏆 Melhor Modelo

- **Modelo:** `Qwen1.5B(d22)`
- **Métrica:** (global)_rouge_F1 (ROUGE-L)
- **F1-Score:** 0.9520

### F1-Score Global por Técnica

**ROUGE-L:**

| Modelo | Mean | Median | Std |
|--------|------|--------|-----|
| Qwen1.5B(d22) | 0.9520 | 1.0000 | 0.0780 |
| Qwen1.5B(b16) | 0.9510 | 1.0000 | 0.0790 |
| Qwen1.5B(d16) | 0.9510 | 1.0000 | 0.0790 |
| Qwen1.5B(d17) | 0.9510 | 1.0000 | 0.0800 |
| Qwen1.5B(d18) | 0.9510 | 1.0000 | 0.0800 |
| Qwen1.5B(d21) | 0.9500 | 1.0000 | 0.0810 |
| Qwen1.5B(b16r8) | 0.9490 | 1.0000 | 0.0800 |
| Qwen1.5B(d23) | 0.9490 | 1.0000 | 0.0800 |
| Qwen1.5B(d13) | 0.9360 | 0.9850 | 0.0860 |
| Qwen1.5B(d14) | 0.9360 | 0.9850 | 0.0860 |
| Qwen1.5B(d15) | 0.9350 | 0.9810 | 0.0870 |
| Qwen1.5B(d25) | 0.9350 | 0.9840 | 0.0920 |
| Qwen1.5B(c) | 0.9340 | 0.9820 | 0.0860 |
| Qwen1.5B(d2) | 0.9330 | 0.9760 | 0.0870 |
| Qwen1.5B(d4) | 0.9330 | 0.9770 | 0.0890 |
| Qwen1.5B(d5) | 0.9330 | 0.9770 | 0.0870 |
| Qwen1.5B(d6) | 0.9330 | 0.9790 | 0.0880 |
| Qwen1.5B(d12) | 0.9330 | 0.9770 | 0.0870 |
| Qwen1.5B(d20) | 0.9200 | 0.9460 | 0.0950 |
| Qwen1.5B(d19) | 0.9190 | 0.9440 | 0.0950 |
| Qwen1.5B(d10) | 0.9120 | 0.9380 | 0.1030 |
| Qwen1.5B(d3) | 0.9010 | 0.9210 | 0.1040 |
| Qwen1.5B(d1) | 0.9000 | 0.9180 | 0.1060 |
| Qwen1.5B(d24) | 0.8950 | 0.9330 | 0.1430 |
| Qwen1.5B(b) | 0.8840 | 0.9040 | 0.1160 |
| Qwen1.5B(d7) | 0.8770 | 0.8990 | 0.1200 |
| Qwen1.5B(d9) | 0.8720 | 0.8900 | 0.1190 |
| Qwen1.5B(d8) | 0.8590 | 0.8760 | 0.1290 |
| Qwen1.5B(d11) | 0.8280 | 0.8590 | 0.1330 |
| Qwen1.5B | 0.6670 | 0.6910 | 0.1780 |

---

<!-- /SECTION: RESULTS -->
<!-- SECTION: OBSERVABILIDADE -->
## 📊 Observabilidade

**Métricas de execução:**
- **SEG** - Tempo de execução em segundos
- **REV** - Número de revisões/tentativas realizadas
- **IT** - Iterações executadas no processamento
- **AGT** - Número de agentes utilizados
- **QTD** - Quantidade de campos preenchidos (somente origem)
- **BYTES** - Tamanho dos dados por campo em bytes (somente origem)
- **OK** - Status de sucesso da execução (0=erro, 1=sucesso)

**Gráficos gerados:** 0 boxplots

**Aba no Excel:**
- `Observabilidade`: Métricas de execução por modelo/agente

---

<!-- /SECTION: OBSERVABILIDADE -->
<!-- SECTION: FOOTER -->
## 📁 Arquivos Gerados

- `comparacao_pubmed(todos).xlsx`
- `comparacao_pubmed(todos).csv`
- `comparacao_pubmed(todos).estatisticas.csv`

---

**Última atualização:** 25/09/2026 09:38

<!-- /SECTION: FOOTER -->
