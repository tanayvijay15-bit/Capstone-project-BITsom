# Chart Specification

## Dashboard Layout & Global Controls
- **Grid architecture:** Tiled 2-column dashboard layout.
- **Cross-filtering:** Selecting a `cell` (`cluster | band`) or `cluster` cross-filters the summary KPI cards and highlights the corresponding series across charts.
- **Interactive filters:** Readers receive `city`, `band`, and `category` filter controls.
- **Mandatory static caption:** "Synthetic dataset generated locally; all metrics are observational and sourced from committed `outputs/` files. Do not interpret regression-based lever estimates as causal proof."

---

## 1. Bottleneck Cell Comparison
- **Analytical question:** Which `cluster | band` cells miss the 10-minute SLA most severely?
- **Chart type:** Horizontal bar chart (comparison rule).
- **Axes & scale:**
  - X-axis: `on_time_pct` (%, fixed `0` to `100` baseline to avoid visual exaggeration).
  - Y-axis: `cell` (`cluster | band`), sorted ascending by `on_time_pct`.
- **Colour palette:** Okabe-Ito colour-blind-safe sequential blue/amber saturation to encode ordered magnitude.
- **Data source:** `outputs/part_b_cell_table.csv` and `outputs/part_b_results.txt` (populate exact `on_time_pct` and order-count columns directly from the committed CSV; do not estimate or round-invent missing cells).
- **Annotations & caveats:** Mark the top three lowest-performing cells with a post-selection bias callout noting they were identified on the same dataset prior to testing; include the fourth-lowest cell from `outputs/part_b_cell_table.csv` for context.

## 2. Estimated Minutes Saved by Fix
- **Analytical question:** How do the three candidate operational fixes compare on model-implied four-week minutes saved?
- **Chart type:** Vertical bar chart (comparison rule).
- **Axes & scale:**
  - X-axis: Fix key (`shorter_radius_0_5km`, `evening_peak_capacity`, `fruits_veg_picking`).
  - Y-axis: Model-implied minutes saved over four weeks (minutes, fixed `0` baseline).
- **Colour palette:** Single colour-blind-safe teal tone.
- **Data source:** `outputs/part_c_results.txt` and `outputs/part_c_regression.csv` (populate exact lever values directly from the committed outputs).
- **Annotations & caveats:** Label every bar as a **model-implied observational estimate**, not realised savings or causal ROI; pair with pilot eligibility and spillover notes from `docs/part_c_findings.md`.

## 3. Cluster Residual Diagnostic
- **Analytical question:** Which delivery clusters retain unexplained mean residuals after OLS modelling?
- **Chart type:** Diverging bar chart (relationship/error rule) sorted descending by mean residual, with a `0.0000` reference line.
- **Axes & scale:**
  - X-axis: `cluster` (all 6 clusters).
  - Y-axis: Mean residual (minutes, `0` baseline / reference line).
- **Colour palette:** Diverging blue/orange colour-blind-safe pair, with `Andheri` visually emphasised and tagged `cause unknown`.
- **Data source:** `outputs/part_c_residual_by_cluster.csv`:

| Rank | Cluster | Mean Residual (min) | Direction vs. `0` | Diagnostic Tag |
| --- | --- | --- | --- | --- |
| 1 | `Andheri` | `+0.9345` | Above `0` (slower than model) | `cause unknown` (primary audit target) |
| 2 | `Koramangala` | `+0.3145` | Above `0` (slower than model) | Positive residual |
| 3 | `Whitefield` | `+0.1895` | Above `0` (slower than model) | Positive residual |
| 4 | `Powai` | `-0.4657` | Below `0` (faster than model) | Negative residual |
| 5 | `HSR Layout` | `-0.4916` | Below `0` (faster than model) | Negative residual |
| 6 | `Thane` | `-0.4986` | Below `0` (faster than model) | Negative residual |