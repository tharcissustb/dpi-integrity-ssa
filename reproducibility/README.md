# Reproduction and provenance

Run `python reproduce.py` and `python framework_figure.py` from this directory. Python packages and tested versions are in requirements.txt and environment.json. The scripts rebuild sensitivity CSVs and the national/programme/framework vector figures from frozen inputs. No causal model is fitted.

The original categorical score is reconstructed and checked against the inherited panel. The original 47-economy sample is held fixed for weighting/aggregation/item checks. Unknown-as-missing scenarios use their own matched complete-case samples (7 and 5 economies); Rwanda is unavailable in these scenarios. Missing numerical CSV cells are unavailable, not zero. Geometric/minimum and architecture-neutral summaries are diagnostic alternatives, not validated indices.

Workbook B retains live original calculations. Sheets 31–36 are clearly labeled analysis/documentation snapshots. Rerun Python and replace corresponding result tables after input changes; they are not automatically recalculated by Excel. The workbook retains quarantined legacy thesis variables for traceability; pay_use and legacy outcome fields do not enter the manuscript analysis.

Frozen data were exported from the supplied predecessor workbook. Official GTMI December 2025 comparison contains 2,970 matching entries. Exact predecessor WGI/WDI retrieval timestamps and the original contextual figure-generation script were not recovered. The contextual figure is preserved as supplied and moved to Supplement A2; supplied contextual CSVs and metadata remain available. This is a limitation, not a claim of a new independent API download.

The supplied paper archive contains 67 distinct PDFs. full_text_inventory_sha256.csv records names, sizes and hashes without redistributing copyrighted papers. The earlier 70-selection report cannot be reconciled beyond identifying three unknown records. Evidence verification CSV distinguishes selected source-passage checks, official documentation checks and bibliography/co-author assessment only.

Primary access points: GTMI https://datacatalog.worldbank.org/search/dataset/0037889/govtech-dataset ; ID4D https://id4d.worldbank.org/global-dataset ; NISR https://statistics.gov.rw/sites/default/files/documents/2025-07/EICV7_VUP_Thematic_Report__0.pdf ; LODA https://www.loda.gov.rw/updates/news-detail/loda-launches-awareness-campaign-to-help-vup-recipients-access-support-through-digital-payments ; WGI https://www.worldbank.org/en/publication/worldwide-governance-indicators ; poverty https://data.worldbank.org/indicator/SI.POV.DDAY . Source documents retain their original rights; third-party article PDFs are not included.

AI assistance: OpenAI ChatGPT/Codex assisted drafting, deterministic code preparation and schematic plotting. Model version was not recorded. Source definitions, assumptions and code are supplied; the outputs do not validate the conceptual framework.
