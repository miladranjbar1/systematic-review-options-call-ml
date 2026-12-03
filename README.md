# Options Trading Activity, Machine Learning, and Short-Horizon Stock Returns

## Screening-log analysis package

This repository package contains the final screening log and a reproducible descriptive-analysis script for a systematic review examining whether option-market activity and machine-learning methods inform stock-return outcomes. The workbook is the source of record; all counts below refer to the supplied workbook `screening-log_final.xlsx`.

## Data inventory

| Worksheet | Rows (excluding header/title rows) | Role |
|---|---:|---|
| `Database_records` | 159 | Round 1 records; source database, bibliographic metadata, decision and screening annotations |
| `Round2_records` | 529 | Round 2 records |
| `Round3_records` | 251 | Round 3 Scopus records |
| `Round4_records` | 1,024 | Current Round 4 records: 588 WoS-588, 340 Scopus-340, 91 WoS-91, 5 EBSCO-BSC |
| `Round4_superseded` | 28 | Earlier WoS file rows explicitly superseded; excluded from current Round 4 counts |
| `Searches` | 13 | Search strings, reported hit/export counts, dates and verification notes |
| `Summary` | 121 | Workbook summary (formula-based) |
| `README` | 29 | Workbook provenance and methodological notes |

Counts treat a spreadsheet record as a row, not necessarily a unique study. Screening rounds and database exports overlap; do not add their row totals to estimate unique records. The workbook records duplicates explicitly.

## Verified descriptive distributions

### Round 1 (`Database_records`, n = 159)

**Database:** Web of Science 87; Scopus 45; EconLit 27.

**Decision:** Exclude 102; Include 29; Duplicate 27; Include (review) 1.

**Publication year:** 1994–2026, with year missingness not reported in this distribution. Most frequent years are 2024 (27), 2022 (19), 2025 (17), and 2023 (17).

### Round 2 (`Round2_records`, n = 529)

**Source label:** WoS2 451; Scopus2 68; EconLit 10. **Decision:** Exclude 368; Duplicate 106; Include 55.

### Round 3 (`Round3_records`, n = 251)

**Source label:** Scopus3 251. **Decision:** Exclude 178; Duplicate 54; Include 19.

### Current Round 4 (`Round4_records`, n = 1,024)

**Source label:** WoS-588 588; Scopus-340 340; WoS-91 91; EBSCO-BSC 5. **Decision:** Duplicate 465; Exclude 446; Include 109; Include (review) 4.

**Layer labels:** B 82; A/B 25; A 2; em dash 4; blank 911. **Directness labels:** partial 73; indirect 36; em dash 4; blank 911. Blank fields predominantly reflect excluded or duplicate rows and should not be interpreted as zero/absence of the construct.

The workbook defines the layers as A (core, stock-return outcome within one week), B (supplementary, other stock outcomes), and C (adjacent option-price outcome, excluded from the main synthesis). Actual Round 4 layer values observed are A, A/B, B, and em dash; no C value appears in the distribution. Directness is coded direct, partial, or indirect in the workbook.

## Review scope and screening notes

The workbook describes a review of option activity / options-related measures and stock-return prediction, including machine-learning approaches. Screening was performed at title/abstract level by one reviewer, without an independent second screener. Full text was assessed for only three studies. The file itself flags verification gaps, including that four of 251 Round 3 decisions were not documented from supplied abstracts and that certain historic search exports/strings were unavailable or only partially documented. Consult the `README` and `Searches` tabs for item-level provenance and the precise verification status of each search.

The search documentation reports, among other items, Scopus history entries with 68, 247, and 340 hits; WoS Core 91; WoS 588; and EBSCO S1 5. These are search/export counts, not mutually exclusive included studies. The workbook explains where export linkage is inferred from matching counts or title overlap rather than independently rechecked.

## Reproduce the analysis

Requires Python 3.9 or later. From this directory:

```bash
python -m pip install -r requirements.txt
python analysis.py screening-log_final.xlsx --outdir analysis-output
```

The script prints distributions for available fields (`Database`, `Year`, `Decision`, `Layer`, `Directness`, and `DocType`) separately for each of the four screening rounds. It writes per-variable CSV files and `analysis-output/all_distributions.csv` (UTF-8 with BOM for spreadsheet compatibility). The superseded sheet is reported separately and is not included in current-round totals.

## Package contents

- `screening-log_final.xlsx` — supplied final workbook; unchanged source data.
- `analysis.py` — reproducible descriptive summaries from workbook sheets.
- `requirements.txt` — runtime dependencies.

## Interpretation and reporting boundaries

These outputs are descriptive audits of the screening log. They do not establish a PRISMA flow diagram, a final unique-study count, a risk-of-bias assessment, or an effect estimate. Inclusion counts are screening decisions as coded in the workbook and should not be presented as full-text-confirmed studies. Before a Q1 journal submission, resolve the workbook’s flagged verification gaps, establish deduplication and flow counts at the unique-record level, complete independent screening / adjudication if required by the protocol, and report full-text eligibility and synthesis methods transparently.

## Citation and provenance

Cite the underlying studies from their bibliographic records and DOI fields in the workbook. This package is an analysis aid, not a published protocol or completed evidence synthesis. The workbook’s own dates are retained verbatim; its README labels the export date as 27 November 2026 and later log revisions as 3 December 2026.
