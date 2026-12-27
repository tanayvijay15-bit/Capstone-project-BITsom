# Blinkit Delivery SLA Diagnostic

An end-to-end operations analytics capstone for **BITSoM (Business Analytics with Generative & Agentic AI)** diagnosing 10-minute delivery SLA performance across Mumbai and Bengaluru (Parts A–D) using synthetic data generated locally via `generate_data.py` and a grounded AI audit trail. No real, scraped, or proprietary Blinkit data is stored in this repository.

> **Fingerprint (`outputs/fingerprint.txt`):** `orders_raw.csv rows = 9060` · `sum of items = 37016` · `sum of store_id = 59229`  
> **AI-Assistance Disclosure:** Code structure for `code/part_a.py`, `code/part_b.py`, and `code/part_c.py` was drafted and debugged with AI assistance; all scripts were executed locally and every reported metric comes from committed `outputs/` files. Do not commit `data/`, images, or PDFs.

---

## Business Questions
- Which `cluster | band` cells show the lowest on-time rates under the 10-minute SLA?
- How large is the difference between standard (`<= 10` min) and strict (`< 10` min) SLA definitions?
- What do the hypothesis tests, OLS model, cluster residuals, and operational lever estimates show—and where are the limits of inference?

## Dataset Overview
- **Source & scale:** Synthetic dataset generated locally by `generate_data.py` (`9,060` raw rows → **8,734** clean rows after removing `60` exact duplicates and `266` blank `delivery_min` rows).
- **Schema & span:** Exact column definitions and date spans are documented in `docs/data_dictionary.md` and `docs/kpi_tree.md`.
- **Repository hygiene:** `data/`, `__pycache__/`, `*.pyc`, images, and PDFs are excluded via `.gitignore`.

## Tools & Technologies
| Layer | Stack / Artefacts |
| --- | --- |
| **Compute & statistics** | Python, `pandas`, `numpy`, `scipy` (`requirements.txt`) |
| **Workflow & VCS** | VS Code PowerShell, Git, GitHub (`Capstone-project-BITsom`) |
| **Documentation & audit** | Markdown (`docs/`, `agent/`), committed CSV/TXT summaries (`outputs/`) |

## Methodology
1. **Data cleaning:** Drop `60` exact duplicates (keep first) and `266` blank `delivery_min` records. Replace `23` `delivery_min` values `> 90` with `median_valid_delivery` (`9.0000`) and `42` `distance_km` values `> 10` with `median_valid_distance` (`1.8000`), computed on de-duplicated valid rows beforehand. Standardise `17` cluster spellings into `6` clusters (`Andheri`, `Koramangala`, `Whitefield`, `Powai`, `HSR Layout`, `Thane`) and `10` category spellings into `5` categories.
2. **SLA & bottleneck analysis:** Compare `<= 10` min vs. `< 10` min compliance and rank `cluster | band` cells.
3. **Testing, regression & agent audit:** Run the prescribed hypothesis tests (explicitly flagging post-selection bias on Test 1 and non-rejection on Test 2: `p = 0.2697`, `reject_h0 = no`), fit OLS (`R² = 0.6790`), inspect all six cluster residuals, and audit grounded vs. baseline agent runs in `agent/verification_log.md`.

## Key Findings & Recommendations
| Metric / Item | Recorded Value | Notes / Source |
| --- | --- | --- |
| **SLA compliance (`<= 10`m vs `< 10`m)** | `77.9025%` vs `65.0905%` | `12.8120 pp` boundary gap (`outputs/part_a_results.txt`) |
| **Top bottlenecks** | `Andheri \| Evening` (`8.2627%`), `Koramangala \| Evening` (`30.5785%`), `Whitefield \| Lunch` (`51.4986%`) | Followed by `Powai \| Evening` (`70.1717%`) (`outputs/part_b_cell_table.csv`) |
| **Hypothesis Test 2** | `p = 0.2697`, `reject_h0 = no` | Insufficient evidence of a difference, not proof of equality |
| **OLS fit** | `R² = 0.6790` | From `outputs/part_c_results.txt` / `outputs/part_c_regression.csv` |
| **Cluster residuals (min)** | `Andheri` `+0.9345` (`cause unknown`), `Koramangala` `+0.3145`, `Whitefield` `+0.1895`, `Powai` `-0.4657`, `HSR Layout` `-0.4916`, `Thane` `-0.4986` | From `outputs/part_c_residual_by_cluster.csv` |
| **Lever 1 (model-implied)** | `shorter_radius_0_5km` (`9,028.5037` min) | 4-week observational estimate; not causal proof |
| **Lever 2 (model-implied)** | `evening_peak_capacity` (`7,017.7456` min) | 4-week observational estimate; not causal proof |
| **Lever 3 (model-implied)** | `fruits_veg_picking` (`2,960.5123` min) | 4-week observational estimate; not causal proof |

## Charts
Defined in `docs/chart_spec.md` (tiled 2-column dashboard layout with `cell` / `cluster` cross-filtering and `city`, `band`, `category` filters):
- **Bottleneck Cell Comparison** — `outputs/part_b_cell_table.csv` (horizontal bar chart, `0–100` baseline, Okabe-Ito palette)
- **Estimated Minutes Saved by Fix** — `outputs/part_c_results.txt` / `outputs/part_c_regression.csv` (vertical bar chart, `0` baseline)
- **Cluster Residual Diagnostic** — `outputs/part_c_residual_by_cluster.csv` (diverging bar chart around `0`, all 6 clusters)

## Project Structure
```text
blinkit-delivery-sla-diagnostic/
├── generate_data.py, helpers.py, requirements.txt, .gitignore
├── code/     # part_a.py, part_b.py, part_c.py
├── outputs/  # fingerprint.txt, part_*_results.txt, CSV tables
├── docs/     # executive_memo.md, kpi_tree.md, data_dictionary.md, chart_spec.md, part_*_findings.md
└── agent/    # agent_spec.md, grounding_pack.md, baseline_run.md, run_1.md, verification_log.md    