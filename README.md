# Replication of Colantone and Stanig (2018), "Global Competition and Brexit"

Problem Set 3, Empirical Methods (HS 2026), University of Zurich

Silvan Kälin (20613907), Gabriel Prautsch (20709010), Hugo Miguel Espositos Ferraez (21714753), Sophie Kosima Meierhofer (22617344)

## Original paper and data

- Paper: Colantone, I., and Stanig, P. (2018). Global Competition and Brexit. *American Political Science Review*, 112(2), 201–218.
- Data: the two `.dta` files are taken unchanged from the authors' replication package on Harvard Dataverse, https://doi.org/10.7910/DVN/AL1A4Q. The authors' Stata code and codebook are not included in this repository.
- Map boundaries for Figure 5: NUTS 2013 boundaries from Eurostat GISCO, https://gisco-services.ec.europa.eu/distribution/v2/nuts/ (accessed [DATE]). © EuroGeographics for the administrative boundaries.

## Repository structure

```
.
├── README.md
├── PS3_report.Rmd                        # master file: runs the whole analysis and produces the report
├── figure5_map.py                        # Python script that draws the map and saves figure5_map.png
├── figure5_map.png                       # output of figure5_map.py, included in the report as Figure 5
├── Replication_DB_Regional.dta           # 167 NUTS-3 regions
└── Replication_DB_Individual_Wave8.dta   # British Election Study, Wave 8
```

## How to reproduce the report

1. Download the repository.
2. Optional: run `python figure5_map.py` to recreate `figure5_map.png` (requires Python 3 with pandas, geopandas and matplotlib, and an internet connection to download the GISCO boundaries). The PNG is already included, so this step can be skipped.
3. Open `PS3_report.Rmd` in RStudio and click **Knit** (Ctrl+Shift+K). Missing R packages are installed automatically on the first run.

## Which code produces which output

| Output in the report | Code |
|---|---|
| Figure 4: Leave share vs. immigration and import shock (Section 3) | chunk `figure4` |
| Table 1: regional-level results (Section 3) | chunks `table1-models`, `table1` |
| Table 6: omitted variable bias, proxies for the manufacturing downfall (Section 4) | chunk `table6` |
| Table 7: regional robustness to alternative geographical specifications (Section 5) | chunk `table7` |
| Table 8: individual-level robustness to alternative geographical specifications (Section 5) | chunk `table8` |
| Table 3: individual-level results (Appendix) | chunks `table3-probit`, `table3-hierarchical`, `table3-ivprobit`, `table3` |
| Table 5: attitudes towards immigration (Appendix) | chunks `table5-models`, `table5` |
| Figure 5: Leave share and NUTS boundaries (Appendix) | `figure5_map.py` |

All R code is also printed in the appendix of the report.

## Software

- R [version] with haven, sandwich, lmtest, lme4, AER, numDeriv, ggplot2 and patchwork (versions: see `sessionInfo()`).
- Python [version] with pandas, geopandas and matplotlib (Figure 5 only).

## Notes on the replication

The original analysis was done in Stata. We re-implemented it in R. The authors' do-file refers to `immigrant_arrival`; the variable in the data is `immigrant_arrivals`.
