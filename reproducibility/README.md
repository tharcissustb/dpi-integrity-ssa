# Reproduction materials

This package accompanies the manuscript dated 14 December 2026 and Supplementary Materials A and B. It preserves the numerical input extracts and distinguishes national capability summaries from programme-level delivery statistics. The Rwanda application is descriptive; no causal model is fitted.

## Run

From this directory, run:

```bash
python reproduce.py
python framework_figure.py
```

Both scripts resolve paths relative to their own location. Dependencies are listed in `requirements.txt`; the retained environment record identifies the earlier numerical build. `reproduce.py` writes six CSV outputs to `results/` and national/programme vector figures to `../figs/`. `framework_figure.py` writes the conditional framework as PDF and PNG. The framework graphic is a schematic of proposed relationships.

## Measurement and data

The baseline categorical composite is reconstructed from frozen inputs. Weighting, item-omission, and aggregation comparisons retain the same 47 economies. Unknown-as-missing scenarios use matched complete-case subsets of seven and five economies; neither includes Rwanda. Blank numerical CSV entries denote unavailable results. Architecture-neutral and alternative aggregation specifications assess measurement sensitivity rather than validate an index.

Workbook sheets 06–08 and 12 retain formula-based calculations. Sheets 31–33 contain script-generated sensitivity snapshots. After an input change, rerun the script and replace the associated snapshot tables; Excel does not regenerate those scenarios automatically. Documentation worksheets 03 and 34 reproduce the current proposition and workflow mappings, also supplied as CSV files. Raw worksheet headers are on row 5 and observations begin on row 6.

## Figures and manuscript identifiers

- Main Figure 1: conditional framework (`Figure_Framework.pdf` and `.png`). P2 includes corrective authority and follow-up. C0–C3 describe alternative configurations without progression arrows.
- Main Figure 2: VUP delivery and access (`Figure_Programme_Delivery.pdf`).
- Supplementary Figure A1: Rwanda national capability profile (`Figure_R1_National_Profile.pdf`).
- Supplementary Figure A2: regional context (`Figure_1_Context.pdf`). Historical `Fig1` worksheet and CSV names refer to this contextual figure and are retained for reference compatibility.

## Provenance

The GTMI comparison contains 2,970 matching entries. This establishes transcription agreement with the archived official release. Original predecessor WGI/WDI retrieval timestamps are unavailable; those predecessor outcomes and the unresolved `pay_use` variable do not enter the national diagnostic. The separate contextual extract retains its recorded source notes and observation years. Its original figure-generation script is unavailable, so the contextual figure is retained with the frozen supporting tables.

The historical literature inventory records 67 distinct PDF files against an earlier report of 70 selections. Three records remain unidentified. These historical counts do not define a current systematic-review corpus. The inventory includes filenames, sizes, and hashes without redistributing copyrighted papers. `evidence_verification.csv` distinguishes source-specific verification scope; bibliographic checks do not imply independent appraisal of every passage.

Source locators are recorded in the bibliography, workbook, and `source_manifest.json`. The repository-level `SHA256SUMS.csv` identifies the deposited files. `INPUT_SHA256.json` records frozen numerical inputs. Cite the commit corresponding to the version used for submission.

## Assistance disclosure

OpenAI ChatGPT/Codex assisted code preparation, numerical checking, figure preparation, and documentation. These uses are disclosed in the manuscript declarations. Source interpretation and final scientific responsibility remain with the authors.
