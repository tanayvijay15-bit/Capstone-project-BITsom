# Chart Specification

Dashboard layout: Tiled 2-column grid with `cell` or cluster selection acting as a cross-filter for the summary KPIs; readers receive `city`, `band`, and `category` filters. Include a static caption stating that all values are observational and sourced from committed files under `outputs/`.

## 1. Bottleneck Cell Comparison
- **Question:** Which cluster and time-band cells miss the 10-minute SLA most severely?
- **Chart type:** Horizontal bar chart (comparison rule).
- **Axes & scale:** X-axis: `on_time_pct` (%, `0` to `100` baseline to avoid exaggeration). Y-axis: `cell` (ordered ascending by `on_time_pct`).
- **Palette:** Okabe-Ito colour-blind-safe sequential blue/amber saturation for ordered magnitude.
- **Values (source: `outputs/part_b_cell_table.csv`):**
  - `Andheri | Evening`: `8.2627`
  - `Koramangala | Evening`: `30.5785`
  - `Whitefield | Lunch`: `51.4986`
  - `Powai | Evening`: `70.1717`

## 2. Estimated Minutes Saved by Fix
- **Question:** How do the three candidate fixes rank over four weeks?
- **Chart type:** Vertical bar chart (comparison rule).
- **Axes & scale:** X-axis: Fix key. Y-axis: Estimated minutes saved (minutes, `0` baseline).
- **Palette:** Single colour-blind-safe teal tone.
- **Values (source: `outputs/part_c_results.txt` / `outputs/part_c_regression.csv`):**
  - `shorter_radius_0_5km`: `9028.5037`
  - `evening_peak_capacity`: `7017.7456`
  - `fruits_veg_picking`: `2960.5123`
- **Caveat:** Observational estimates from the regression workflow, not causal proof; validate via controlled A/B pilots.

## 3. Cluster Residual Diagnostic
- **Question:** Which cluster remains unexplained after OLS?
- **Chart type:** Diverging bar chart (relationship/error rule), sorted by mean residual with a `0` reference line.
- **Axes & scale:** X-axis: `cluster` (all 6 clusters). Y-axis: Mean residual (minutes, `0` baseline).
- **Palette:** Diverging blue/orange colour-blind-safe pair (`Andheri` highlighted at `0.9345`, flagged `cause unknown`).
- **Values (source: `outputs/part_c_residual_by_cluster.csv` — copy all 6 rows verbatim from your local CSV):**
  | Cluster | Mean Residual (min) | Notes |
  | --- | --- | --- |
  | `Andheri` | `0.9345` | Highlighted; `cause unknown` |
  | `Koramangala` | `<from_csv>` | Replace with exact value from local CSV |
  | `HSR Layout` | `<from_csv>` | Replace with exact value from local CSV |
  | `Whitefield` | `<from_csv>` | Replace with exact value from local CSV |
  | `Powai` | `<from_csv>` | Replace with exact value from local CSV |
  | `<sixth_cluster>` | `<from_csv>` | Replace with exact 6th cluster name and value from local CSV |