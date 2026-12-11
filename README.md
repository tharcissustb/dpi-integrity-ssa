# DPI and administrative integrity in sub-Saharan Africa

Reproducibility materials for **When Can Digital Public Infrastructure Strengthen Administrative Integrity in Sub-Saharan Africa? A Conditional Anti-Corruption Framework**.

This repository supports a conceptual framework and a descriptive Rwanda social-protection payment diagnostic. It does **not** estimate a causal effect of DPI on corruption or validate the framework.

## Reproduce the analysis

Use Python 3.12 and run these commands from the repository root:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r reproducibility/requirements.txt
python reproducibility/reproduce.py
python reproducibility/framework_figure.py
python tests/check_results.py
```

The scripts resolve paths relative to their own location. They regenerate six numerical CSV outputs in `reproducibility/results/` and three vector figures in `figs/`. The retained contextual figure (`Figure_1_Context.pdf`) is not regenerated: its original plotting script was not recovered. PDF byte hashes may change because plotting software embeds timestamps; compare numerical outputs and visual content.

## Contents

| Folder/file | Purpose |
|---|---|
| `reproducibility/data/` | Frozen aggregate input extracts and coding map |
| `reproducibility/results/` | Numerical summaries and sensitivity outputs |
| `reproducibility/reproduce.py` | Score reconstruction, sensitivity and data figures |
| `reproducibility/framework_figure.py` | Conceptual framework diagram |
| `reproducibility/evidence_verification.csv` | Source roles, checked locators and verification scope |
| `reproducibility/full_text_inventory_sha256.csv` | Inventory hashes; copyrighted papers are not included |
| `supplementary/` | Supplement A and the 37-sheet evidence/data workbook |
| `tests/check_results.py` | Key numerical, missingness and input-integrity checks |
| `DATA_AND_CODE_RIGHTS.md` | Rights and attribution boundaries |

## Main measurement finding

Under inherited categorical coding, Rwanda's detailed score is 0.678571 and the median among 47 complete SSA economies is 0.385582. The score is an author-constructed recorded-capability summary. Treating explicit unknown responses as missing leaves seven complete economies and **no complete Rwanda score**. Alternative weighting alone does not establish measurement validity.

The 2023/24 NISR programme statistics precede the August 2025 LODA linkage campaign. National indicators, programme statistics and implementation documentation are separate evidence layers. Delay and incomplete payment do not independently establish corruption.

## Provenance and limitations

- 2,970 GTMI comparison pairs agree with the retained official release; this is transcription agreement, not operational validation.
- Original search syntax and three identities in the historical 70-versus-67 full-text discrepancy were not recovered. This is a purposive conceptual study, not a systematic-review corpus.
- Exact predecessor WGI/WDI retrieval timestamps and the original context-figure script remain unavailable. Legacy thesis variables are retained for traceability and excluded from the diagnostic inference.
- Source authentication was selective; the evidence register distinguishes primary passage/data checks from metadata and inherited co-author assessment.
- Workbook formulas remain editable. New sensitivity sheets are snapshots: rerun the scripts and refresh those tables after changing input data.

See `reproducibility/README.md` for detailed source links and assumptions. Internal reviews, correspondence, author-contact metadata, manuscript drafts and article PDFs are excluded.

## Citation and release status

This is a pre-submission reproducibility deposit. Use `CITATION.cff` for the software/data bundle. The paper's author list and publication details will be added to a versioned release after author sign-off. No DOI or journal acceptance is claimed. A later archival DOI can be added after a verified release.

## Assistance disclosure

OpenAI ChatGPT/Codex assisted drafting, deterministic analysis code, numerical checks and plotting. Model version was not recorded. Interpretation, source verification and release approval remain the authors' responsibility.
