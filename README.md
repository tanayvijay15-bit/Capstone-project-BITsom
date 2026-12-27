# Blinkit Delivery SLA Diagnostic

An end-to-end operations analytics capstone for BITSoM (Business Analytics with Generative & Agentic AI) diagnosing 10-minute delivery SLA performance across Mumbai and Bengaluru (Parts A–D) using synthetic data generated locally via `generate_data.py` and a grounded AI audit trail. No real, scraped, or proprietary Blinkit data is stored in this repository.

> **Fingerprint (`outputs/fingerprint.txt`):** `orders_raw.csv rows = 9060` · `sum of items = 37016` · `sum of store_id = 59229`  
> **AI-Assistance Disclosure:** Code structure for `code/part_a.py`, `code/part_b.py`, and `code/part_c.py` was drafted and debugged with AI assistance; all scripts were executed locally and every reported metric comes from committed `outputs/` files. Do not commit `data/`, images, or PDFs.

---

## Business Questions
- Which `cluster × time-band` cells show the lowest on-time rates under the 10-minute SLA?
- How large is the difference between `<= 10` min and `< 10` min SLA definitions?
- What do the hypothesis tests, OLS model, residuals, and operational lever estimates show—and where are the limits of inference?

## Dataset Overview
- **Source & scale:** Synthetic dataset generated locally by `generate_data.py` (`9,060` raw rows → `8,734` clean rows after removing `60` exact duplicates and `266` blank `delivery_min` rows).
- **Schema & span:** Exact column definitions and date spans are not repeated here; check `docs/data_dictionary.md` and `docs/kpi_tree.md`.
- **Repository hygiene:** `data/`, `__pycache__/`, `*.pyc`, images, and PDFs are excluded via `.gitignore`.

## Tools & Technologies
- **Code & analysis:** Python (`requirements.txt`), with `pandas`, `numpy`, and `scipy` used across the pipeline.
- **Environment & VCS:** VS Code PowerShell, Git, and GitHub.
- **Documentation & audit:** Markdown specs and logs in `docs/` and `agent/`, paired with committed CSV/TXT files in `outputs/`.

## Methodology
- **Data cleaning:** Drop `60` exact duplicates (keep first) and `266` blank `delivery_min` records. Replace `23` `delivery_min` values `> 90` with `median_valid_delivery` (`9.0000`) and `42` `distance_km` values `> 10` with `median_valid_distance` (`1.8000`), each computed on de-duplicated valid rows prior to replacement. Standardise `17` cluster spellings to `6` clusters and `10` category spellings to `5` categories.
- **SLA & bottleneck analysis:** Compare `<= 10` min vs. `< 10` min compliance and rank `cluster × time-band` cells.
- **Testing, regression & agent audit:** Run the prescribed hypothesis tests (with post-selection and non-rejection caveats), fit OLS (`R² = 0.6790`), inspect cluster residuals, and audit grounded vs. baseline agent runs in `agent/verification_log.md`.

## Key Findings & Recommendations
| Metric / Item | Recorded Value | Notes / Source |
| --- | --- | --- |
| **SLA compliance (`<= 10`m vs `< 10`m)** | `77.9025%` vs `65.0905%` | `12.8120 pp` boundary gap (`outputs/part_a_results.txt`). |
| **Top bottlenecks** | `Andheri \| Evening` (`8.2627%`), `Koramangala \| Evening` (`30.5785%`), `Whitefield \| Lunch` (`51.4986%`) | Followed by `Powai \| Evening` (`70.1717%`) (`outputs/part_b_cell_table.csv`). |
| **Hypothesis Test 2** | `p = 0.2697`, `reject_h0 = no` | Insufficient evidence of a difference, not proof of equality. |
| **OLS fit** | `R² = 0.6790` | From committed `outputs/part_c_results.txt` / `outputs/part_c_regression.csv`. |
| **Residual diagnostic** | `Andheri`: `+0.9345` min (`cause unknown`) | Remaining 5 cluster residuals are in `outputs/part_c_residual_by_cluster.csv`. |
| **Lever 1 (observational)** | `shorter_radius_0_5km` (`9,028.5037` min) | 4-week estimate; not causal proof. |
| **Lever 2 (observational)** | `evening_peak_capacity` (`7,017.7456` min) | 4-week estimate; not causal proof. |
| **Lever 3 (observational)** | `fruits_veg_picking` (`2,960.5123` min) | 4-week estimate; not causal proof. |

## Project Structure
- `generate_data.py`, `helpers.py`, `requirements.txt`, `.gitignore` — Synthetic generator, shared helpers, dependencies, and ignore rules.
- `code/` — `part_a.py`, `part_b.py`, and `part_c.py`.
- `outputs/` — `fingerprint.txt`, `part_*_results.txt`, and CSV tables (`part_b_*_table.csv`, `part_c_regression.csv`, `part_c_residual_by_cluster.csv`).
- `docs/` — `executive_memo.md`, `kpi_tree.md`, `data_dictionary.md`, `chart_spec.md`, `part_b_findings.md`, and `part_c_findings.md`.
- `agent/` — `agent_spec.md`, `grounding_pack.md`, `baseline_run.md`, `run_1.md`, and `verification_log.md`.

## Installation & Execution
Always run from the repository root (`blinkit-delivery-sla-diagnostic`), never from inside `code/`:

```powershell
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py