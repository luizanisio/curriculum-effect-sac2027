# Comparação Gold vs Modelos

**Data de geração:** 13/10/2026 17:55

---
<!-- SECTION: OVERVIEW -->
## 📋 Visão Geral

**Experimento:** Comparação Gold vs Modelos

**Objetivo:** Análise comparativa configurada via YAML.

**Escopo da análise:**
- **Origem:** `id`
- **Destinos:** 31 modelos/abordagens
  - `Gold`
  - `Qwen7B`
  - `Qwen7B(b)`
  - `Qwen7B(b16)`
  - `Qwen7B(b16r8)`
  - `Qwen7B(c)`
  - `Qwen7B(d1)`
  - `Qwen7B(d2)`
  - `Qwen7B(d3)`
  - `Qwen7B(d4)`
  - `Qwen7B(d5)`
  - `Qwen7B(d6)`
  - `Qwen7B(d7)`
  - `Qwen7B(d8)`
  - `Qwen7B(d9)`
  - `Qwen7B(d10)`
  - `Qwen7B(d11)`
  - `Qwen7B(d12)`
  - `Qwen7B(d13)`
  - `Qwen7B(d14)`
  - `Qwen7B(d15)`
  - `Qwen7B(d16)`
  - `Qwen7B(d17)`
  - `Qwen7B(d18)`
  - `Qwen7B(d19)`
  - `Qwen7B(d20)`
  - `Qwen7B(d21)`
  - `Qwen7B(d22)`
  - `Qwen7B(d23)`
  - `Qwen7B(d24)`
  - `Qwen7B(d25)`
- **Documentos analisados:** 197
- **Campos comparados:** 8
  - `entities`
  - `entities.text`
  - `entities.tag`
  - `entities.abbr`
  - `relations`
  - `relations.reltype`
  - `Entidades`
  - `Relacoes`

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
| `Entidades` | ROUGE-L, ROUGE-2 |
| `Relacoes` | ROUGE-L, ROUGE-2 |
| `entities` | ROUGE-L, ROUGE-2 |
| `entities.abbr` | ROUGE-L, ROUGE-2 |
| `entities.tag` | ROUGE-L, ROUGE-2 |
| `entities.text` | ROUGE-L, ROUGE-2 |
| `relations` | ROUGE-L, ROUGE-2 |
| `relations.reltype` | ROUGE-L, ROUGE-2 |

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

- **Modelo:** `Qwen7B(d24)`
- **Métrica:** (global)_rouge2_F1 (ROUGE-2)
- **F1-Score:** 0.7720

### F1-Score Global por Técnica

**ROUGE-2:**

| Modelo | Mean | Median | Std |
|--------|------|--------|-----|
| Qwen7B(d24) | 0.7720 | 0.7890 | 0.0920 |
| Qwen7B(d18) | 0.7410 | 0.7550 | 0.0960 |
| Qwen7B(d16) | 0.7380 | 0.7530 | 0.0900 |
| Qwen7B(d7) | 0.7350 | 0.7490 | 0.0950 |
| Qwen7B(d10) | 0.7350 | 0.7440 | 0.0940 |
| Qwen7B(d17) | 0.7340 | 0.7530 | 0.1080 |
| Qwen7B(d8) | 0.7320 | 0.7470 | 0.0920 |
| Qwen7B(d9) | 0.7310 | 0.7430 | 0.0870 |
| Qwen7B(b16) | 0.7300 | 0.7480 | 0.0970 |
| Qwen7B(b) | 0.7270 | 0.7410 | 0.0940 |
| Qwen7B(d21) | 0.7170 | 0.7380 | 0.0950 |
| Qwen7B(d22) | 0.7010 | 0.7200 | 0.1060 |
| Qwen7B(b16r8) | 0.6950 | 0.7170 | 0.1060 |
| Qwen7B(d23) | 0.6950 | 0.7190 | 0.1160 |
| Qwen7B(c) | 0.6740 | 0.6910 | 0.1120 |
| Qwen7B(d13) | 0.6690 | 0.6870 | 0.1100 |
| Qwen7B(d14) | 0.6650 | 0.6860 | 0.1120 |
| Qwen7B(d2) | 0.6620 | 0.6770 | 0.1120 |
| Qwen7B(d5) | 0.6620 | 0.6750 | 0.1130 |
| Qwen7B(d12) | 0.6600 | 0.6700 | 0.1140 |
| Qwen7B(d19) | 0.6600 | 0.6750 | 0.0970 |
| Qwen7B(d6) | 0.6580 | 0.6790 | 0.1260 |
| Qwen7B(d25) | 0.6580 | 0.6720 | 0.1060 |
| Qwen7B(d4) | 0.6560 | 0.6720 | 0.1220 |
| Qwen7B(d20) | 0.6540 | 0.6790 | 0.1250 |
| Qwen7B(d15) | 0.6530 | 0.6700 | 0.1050 |
| Qwen7B(d1) | 0.6090 | 0.6360 | 0.1470 |
| Qwen7B(d3) | 0.6020 | 0.6420 | 0.1580 |
| Qwen7B(d11) | 0.5810 | 0.5910 | 0.1080 |
| Qwen7B | 0.5350 | 0.5390 | 0.1250 |

**ROUGE-L:**

| Modelo | Mean | Median | Std |
|--------|------|--------|-----|
| Qwen7B(d24) | 0.7290 | 0.7420 | 0.0920 |
| Qwen7B(d16) | 0.7020 | 0.7090 | 0.0870 |
| Qwen7B(d18) | 0.7010 | 0.7070 | 0.0930 |
| Qwen7B(d10) | 0.6970 | 0.7010 | 0.0900 |
| Qwen7B(d7) | 0.6960 | 0.7020 | 0.0900 |
| Qwen7B(d17) | 0.6960 | 0.7080 | 0.1040 |
| Qwen7B(d9) | 0.6940 | 0.7050 | 0.0850 |
| Qwen7B(d8) | 0.6920 | 0.7000 | 0.0880 |
| Qwen7B(b16) | 0.6900 | 0.7000 | 0.0920 |
| Qwen7B(b) | 0.6890 | 0.6940 | 0.0890 |
| Qwen7B(d21) | 0.6780 | 0.6850 | 0.0890 |
| Qwen7B(d22) | 0.6690 | 0.6790 | 0.1010 |
| Qwen7B(d23) | 0.6630 | 0.6790 | 0.1100 |
| Qwen7B(b16r8) | 0.6610 | 0.6690 | 0.1010 |
| Qwen7B(c) | 0.6420 | 0.6540 | 0.1070 |
| Qwen7B(d13) | 0.6410 | 0.6570 | 0.1070 |
| Qwen7B(d14) | 0.6390 | 0.6550 | 0.1070 |
| Qwen7B(d19) | 0.6340 | 0.6440 | 0.0950 |
| Qwen7B(d5) | 0.6330 | 0.6420 | 0.1090 |
| Qwen7B(d2) | 0.6320 | 0.6440 | 0.1080 |
| Qwen7B(d12) | 0.6310 | 0.6440 | 0.1090 |
| Qwen7B(d4) | 0.6290 | 0.6410 | 0.1160 |
| Qwen7B(d6) | 0.6290 | 0.6470 | 0.1210 |
| Qwen7B(d25) | 0.6280 | 0.6440 | 0.1030 |
| Qwen7B(d20) | 0.6250 | 0.6440 | 0.1210 |
| Qwen7B(d15) | 0.6230 | 0.6310 | 0.1010 |
| Qwen7B(d1) | 0.5920 | 0.6130 | 0.1430 |
| Qwen7B(d3) | 0.5860 | 0.6160 | 0.1530 |
| Qwen7B(d11) | 0.5640 | 0.5680 | 0.1040 |
| Qwen7B | 0.5170 | 0.5210 | 0.1230 |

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

- `comparacao_semclinbr(todos).xlsx`
- `comparacao_semclinbr(todos).csv`
- `comparacao_semclinbr(todos).estatisticas.csv`

---

**Última atualização:** 13/10/2026 17:55

<!-- /SECTION: FOOTER -->
