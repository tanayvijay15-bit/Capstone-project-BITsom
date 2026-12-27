# Grounding Pack — Blinkit Delivery SLA Diagnostic

This pack supplies the verified reference facts an agent must use before answering questions about the synthetic Blinkit capstone repository. Only values confirmed in committed `outputs/` files or explicitly documented in this repository may be cited; do not invent missing figures or edit original AI transcripts.

## 1. Dataset Fingerprint & Cleaning Lineage
- **Fingerprint (`outputs/fingerprint.txt`):** `orders_raw.csv rows = 9060` · `sum of items = 37016` · `sum of store_id = 59229`
- **Cleaning summary:** `9,060` raw synthetic rows → `8,734` clean rows after removing `60` exact duplicates (keep first) and `266` blank `delivery_min` rows.
- **Outlier replacements (computed on de-duplicated valid rows prior to replacement):** `23` `delivery_min` values `> 90` replaced with `median_valid_delivery` (`9.0000`); `42` `distance_km` values `> 10` replaced with `median_valid_distance` (`1.8000`).
- **Standardisation:** `17` cluster spellings → `6` clusters (`Andheri`, `Koramangala`, `Whitefield`, `Powai`, `HSR Layout`, `Thane`); `10` category spellings → `5` categories.

## 2. SLA Boundary Definitions (`outputs/part_a_results.txt`)
- **Standard / inclusive SLA:** `delivery_min <= 10` (`77.9025%` compliance).
- **Strict / exclusive SLA:** `delivery_min < 10` (`65.0905%` compliance).
- **Boundary gap:** `12.8120` percentage points (`77.9025% - 65.0905%`).

## 3. Bottleneck Cells & Order Volumes (`outputs/part_b_cell_table.csv`)
| Rank | Cell (`cluster | band`) | On-Time Rate (`<= 10` min) | Order Volume | Source Check |
| --- | --- | --- | --- | --- |
| 1 | `Andheri \| Evening` | `8.2627%` | Copy exact count from local CSV | Primary bottleneck |
| 2 | `Koramangala \| Evening` | `30.5785%` | Copy exact count from local CSV | Primary bottleneck |
| 3 | `Whitefield \| Lunch` | `51.4986%` | Copy exact count from local CSV | Primary bottleneck |
| 4 (fourth-lowest) | `Powai \| Evening` | `70.1717%` | Copy exact count from local CSV | Reference / fourth-lowest cell |

## 4. Hypothesis Tests & Framing (`outputs/part_b_results.txt`)
- **Test 1 (bottleneck comparison):** Subject to post-selection bias because the three worst-performing cells were identified on the same dataset prior to testing; not independent confirmation of genuine inferiority.
- **Test 2 (non-rejection):** `p = 0.2697`, `reject_h0 = no` (insufficient evidence of a difference, not proof of equality).
- **Test 2 group means:** Copy exact Group A mean, Group B mean, difference, and sample sizes verbatim from `outputs/part_b_results.txt` (do not infer or interpolate).

## 5. OLS Model Comparison & Levers (`outputs/part_c_results.txt`, `outputs/part_c_regression.csv`)
- **Reported fit:** `R² = 0.6790` (observational model fit; not causal proof).
- **Full vs. final model comparison:** Copy exact full-model vs. final-model `R²`, adjusted `R²`, AIC/BIC (if present), predictor counts, and coefficient rows verbatim from `outputs/part_c_results.txt` and `outputs/part_c_regression.csv`.
- **Model-implied 4-week lever estimates (observational):**
  - `shorter_radius_0_5km`: `9,028.5037` min
  - `evening_peak_capacity`: `7,017.7456` min
  - `fruits_veg_picking`: `2,960.5123` min

## 6. Cluster Residuals (`outputs/part_c_residual_by_cluster.csv`)
| Cluster | Residual (min) | Audit Flag |
| --- | --- | --- |
| `Andheri` | `+0.9345` | `cause unknown` (investigate before scaling) |
| `Koramangala` | `+0.3145` | Positive residual |
| `Whitefield` | `+0.1895` | Positive residual |
| `Powai` | `-0.4657` | Negative residual |
| `HSR Layout` | `-0.4916` | Negative residual |
| `Thane` | `-0.4986` | Negative residual |