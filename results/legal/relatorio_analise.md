# Comparação Qwen235b vs Modelos

**Data de geração:** 14/10/2026 01:13

---
<!-- SECTION: OVERVIEW -->
## 📋 Visão Geral

**Experimento:** Comparação Qwen235b vs Modelos

**Objetivo:** Análise comparativa configurada via YAML.

**Escopo da análise:**
- **Origem:** `id`
- **Destinos:** 31 modelos/abordagens
  - `Qwen235b`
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
- **Documentos analisados:** 3948
- **Campos comparados:** 16
  - `Materia`
  - `Dispositivo`
  - `Temas`
  - `Temas.Ponto`
  - `Temas.Argumentos`
  - `Temas.Doutrina`
  - `Temas.Conceitos`
  - `Temas.Explicacao`
  - `Resumo`
  - `Likert`
  - ... e mais 6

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
| `DataJulgamento` | Levenshtein |
| `Dispositivo` | BERTScore, ROUGE-L |
| `Likert` | BERTScore, ROUGE-L |
| `Materia` | BERTScore, ROUGE-L |
| `MetaDados` | BERTScore, ROUGE-L |
| `Partes` | ROUGE-2 |
| `Partes.Nome` | ROUGE-2 |
| `Partes.Tipo` | ROUGE-2 |
| `Resumo` | BERTScore, ROUGE-L |
| `Temas` | BERTScore |
| `Temas.Argumentos` | BERTScore, ROUGE-L |
| `Temas.Conceitos` | BERTScore, ROUGE-L |
| `Temas.Doutrina` | BERTScore, ROUGE-L |
| `Temas.Explicacao` | BERTScore, ROUGE-L |
| `Temas.Ponto` | BERTScore, ROUGE-L |
| `Tipo` | Levenshtein |

### Modelos Utilizados nas Métricas

| Métrica | Alias | Modelo |
|---|---|---|
| `sbert_pequeno` | `MiniLM` | `paraphrase-multilingual-MiniLM-L12-v2` |
| `sbert_medio` | `bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1` | `stjiris/bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1` |
| `sbert_grande` | `E5-Large` | `intfloat/multilingual-e5-large` |
| `bertscore` | `bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1` | `stjiris/bert-large-portuguese-cased-legal-mlm-mkd-nli-sts-v1` |

**Campos especiais:**
- `(global)`: Visão geral do documento completo
- `(estrutura)`: Acurácia estrutural (campos presentes/ausentes)

---

<!-- /SECTION: CONFIG -->
<!-- SECTION: RESULTS -->
## 📊 Resultados Principais

### 🏆 Melhor Modelo

- **Modelo:** `Qwen7B(b)`
- **Métrica:** (global)_sbert_grande_F1 (ROUGE2)
- **F1-Score:** 0.9540

### F1-Score Global por Técnica

**BERTScore:**

| Modelo | Mean | Median | Std |
|--------|------|--------|-----|
| Qwen7B(b) | 0.8190 | 0.8250 | 0.0550 |
| Qwen7B(d9) | 0.8180 | 0.8250 | 0.0600 |
| Qwen7B(d24) | 0.8180 | 0.8250 | 0.0610 |
| Qwen7B(d7) | 0.8160 | 0.8240 | 0.0680 |
| Qwen7B(d8) | 0.8160 | 0.8230 | 0.0650 |
| Qwen7B(d10) | 0.8160 | 0.8220 | 0.0670 |
| Qwen7B(b16) | 0.8150 | 0.8210 | 0.0650 |
| Qwen7B(d21) | 0.8140 | 0.8210 | 0.0660 |
| Qwen7B(d17) | 0.8130 | 0.8220 | 0.0730 |
| Qwen7B(d18) | 0.8130 | 0.8220 | 0.0660 |
| Qwen7B(d16) | 0.8120 | 0.8190 | 0.0650 |
| Qwen7B(b16r8) | 0.8110 | 0.8190 | 0.0750 |
| Qwen7B(d22) | 0.8110 | 0.8190 | 0.0720 |
| Qwen7B(d23) | 0.8100 | 0.8180 | 0.0740 |
| Qwen7B(d25) | 0.7850 | 0.7900 | 0.0580 |
| Qwen7B(d19) | 0.7740 | 0.7800 | 0.0660 |
| Qwen7B(d20) | 0.7740 | 0.7810 | 0.0700 |
| Qwen7B(c) | 0.7670 | 0.7960 | 0.1520 |
| Qwen7B(d4) | 0.7670 | 0.7960 | 0.1510 |
| Qwen7B(d5) | 0.7670 | 0.7960 | 0.1530 |
| Qwen7B | 0.7660 | 0.7710 | 0.0650 |
| Qwen7B(d12) | 0.7660 | 0.7970 | 0.1580 |
| Qwen7B(d6) | 0.7640 | 0.7960 | 0.1590 |
| Qwen7B(d15) | 0.7640 | 0.7760 | 0.0980 |
| Qwen7B(d2) | 0.7570 | 0.7940 | 0.1730 |
| Qwen7B(d14) | 0.7560 | 0.7960 | 0.1790 |
| Qwen7B(d13) | 0.7530 | 0.7960 | 0.1840 |
| Qwen7B(d3) | 0.7470 | 0.7940 | 0.1940 |
| Qwen7B(d1) | 0.7420 | 0.7950 | 0.2030 |
| Qwen7B(d11) | 0.7330 | 0.7900 | 0.2120 |

**ROUGE2:**

| Modelo | Mean | Median | Std |
|--------|------|--------|-----|
| Qwen7B(b) | 0.9540 | 0.9550 | 0.0350 |
| Qwen7B(d9) | 0.9530 | 0.9550 | 0.0440 |
| Qwen7B(d24) | 0.9530 | 0.9550 | 0.0470 |
| Qwen7B(d8) | 0.9520 | 0.9550 | 0.0540 |
| Qwen7B(b16) | 0.9510 | 0.9540 | 0.0510 |
| Qwen7B(d7) | 0.9510 | 0.9550 | 0.0580 |
| Qwen7B(d10) | 0.9510 | 0.9550 | 0.0580 |
| Qwen7B(d16) | 0.9500 | 0.9530 | 0.0510 |
| Qwen7B(d18) | 0.9500 | 0.9530 | 0.0530 |
| Qwen7B(d21) | 0.9500 | 0.9540 | 0.0530 |
| Qwen7B(d17) | 0.9490 | 0.9540 | 0.0650 |
| Qwen7B(d22) | 0.9490 | 0.9540 | 0.0630 |
| Qwen7B(b16r8) | 0.9480 | 0.9530 | 0.0680 |
| Qwen7B(d23) | 0.9480 | 0.9530 | 0.0670 |
| Qwen7B(d25) | 0.9330 | 0.9350 | 0.0350 |
| Qwen7B(d19) | 0.9280 | 0.9310 | 0.0510 |
| Qwen7B(d20) | 0.9270 | 0.9310 | 0.0570 |
| Qwen7B | 0.9200 | 0.9230 | 0.0480 |
| Qwen7B(d15) | 0.9180 | 0.9290 | 0.1000 |
| Qwen7B(d4) | 0.9130 | 0.9440 | 0.1700 |
| Qwen7B(c) | 0.9120 | 0.9440 | 0.1710 |
| Qwen7B(d5) | 0.9120 | 0.9440 | 0.1720 |
| Qwen7B(d6) | 0.9090 | 0.9440 | 0.1800 |
| Qwen7B(d12) | 0.9090 | 0.9440 | 0.1790 |
| Qwen7B(d2) | 0.9010 | 0.9440 | 0.1980 |
| Qwen7B(d14) | 0.8980 | 0.9440 | 0.2050 |
| Qwen7B(d13) | 0.8950 | 0.9440 | 0.2110 |
| Qwen7B(d3) | 0.8880 | 0.9430 | 0.2230 |
| Qwen7B(d1) | 0.8820 | 0.9430 | 0.2340 |
| Qwen7B(d11) | 0.8740 | 0.9420 | 0.2460 |
| Qwen7B(b) | 0.8630 | 0.8670 | 0.0480 |
| Qwen7B(d9) | 0.8620 | 0.8660 | 0.0540 |
| Qwen7B(d24) | 0.8620 | 0.8660 | 0.0550 |
| Qwen7B(d8) | 0.8610 | 0.8650 | 0.0600 |
| Qwen7B(d7) | 0.8600 | 0.8650 | 0.0630 |
| Qwen7B(d10) | 0.8600 | 0.8650 | 0.0630 |
| Qwen7B(b16) | 0.8590 | 0.8650 | 0.0590 |
| Qwen7B(d18) | 0.8580 | 0.8630 | 0.0600 |
| Qwen7B(d21) | 0.8580 | 0.8630 | 0.0600 |
| Qwen7B(d16) | 0.8570 | 0.8610 | 0.0590 |
| Qwen7B(d17) | 0.8570 | 0.8630 | 0.0690 |
| Qwen7B(b16r8) | 0.8550 | 0.8620 | 0.0710 |
| Qwen7B(d22) | 0.8550 | 0.8610 | 0.0670 |
| Qwen7B(d23) | 0.8520 | 0.8580 | 0.0700 |
| Qwen7B(c) | 0.8010 | 0.8300 | 0.1550 |
| Qwen7B(d4) | 0.8010 | 0.8300 | 0.1540 |
| Qwen7B(d5) | 0.8000 | 0.8290 | 0.1560 |
| Qwen7B(d6) | 0.7980 | 0.8290 | 0.1620 |
| Qwen7B(d12) | 0.7980 | 0.8290 | 0.1610 |
| Qwen7B(d2) | 0.7910 | 0.8290 | 0.1780 |
| Qwen7B(d14) | 0.7890 | 0.8290 | 0.1840 |
| Qwen7B(d13) | 0.7870 | 0.8290 | 0.1890 |
| Qwen7B(d25) | 0.7860 | 0.7890 | 0.0540 |
| Qwen7B(d3) | 0.7800 | 0.8270 | 0.2000 |
| Qwen7B(d1) | 0.7740 | 0.8260 | 0.2090 |
| Qwen7B(d20) | 0.7680 | 0.7720 | 0.0670 |
| Qwen7B(d19) | 0.7660 | 0.7700 | 0.0640 |
| Qwen7B(d11) | 0.7640 | 0.8220 | 0.2180 |
| Qwen7B(d15) | 0.7560 | 0.7650 | 0.0960 |
| Qwen7B | 0.7390 | 0.7400 | 0.0600 |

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

- `comparacao_summa(todos).xlsx`
- `comparacao_summa(todos).csv`
- `comparacao_summa(todos).estatisticas.csv`

---

**Última atualização:** 14/10/2026 01:13

<!-- /SECTION: FOOTER -->
