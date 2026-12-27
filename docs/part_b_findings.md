# Part B Findings — Bottleneck Diagnostics & Hypothesis Testing

## 1. Scope, Lineage & Grounding Rules
- **Objective:** Identify which `cluster | band` cells miss the 10-minute delivery SLA most severely across the Mumbai and Bengaluru synthetic dataset, and evaluate whether observed differences survive statistical scrutiny.
- **Data lineage:** Generated locally via `generate_data.py` and cleaned in `code/part_a.py` (no real, scraped, or proprietary Blinkit data). Every table, p-value, group mean, and order count cited in final submissions must come verbatim from `outputs/part_b_results.txt`, `outputs/part_b_cell_table.csv`, `outputs/part_b_band_table.csv`, `outputs/part_b_category_table.csv`, and `outputs/part_b_cluster_table.csv`.
- **Cluster naming alignment:** Standardised clusters across `docs/chart_spec.md` and `outputs/part_c_residual_by_cluster.csv` are `Andheri`, `Koramangala`, `Whitefield`, `Powai`, `HSR Layout`, and `Thane`.

## 2. Bottleneck Cell Diagnostics
- **Structural pattern:** SLA misses concentrate in specific `cluster | band` intersections (especially evening and lunch peaks) rather than behaving as a uniform shift across every store and hour.
- **Reading the cell table (`outputs/part_b_cell_table.csv`):**
  - Rank the top three lowest-performing cells by `on_time_pct` as primary triage candidates.
  - Always include the **fourth-lowest cell** and per-cell **order counts** so reviewers can separate thin-volume noise from high-volume SLA exposure.
  - Cross-check `outputs/part_b_band_table.csv` and `outputs/part_b_category_table.csv` to see whether a cell's weakness is driven by time-of-day congestion or SKU-mix composition.

## 3. Hypothesis Testing & Statistical Rigor

### Test 1 — Bottleneck Cell Comparison & Post-Selection Bias
- **Actual hypotheses:**
  - $H_0$: No difference in the prescribed SLA metric across the compared bottleneck cells (under the test's exact specification in `outputs/part_b_results.txt`).
  - $H_1$: At least one compared cell differs from the null specification.
- **Why post-selection bias occurs:** Selecting the three worst-performing `cluster | band` cells by inspecting `on_time_pct` on the **same dataset** prior to running Test 1 makes the comparison endogenous. Conditioning on extreme order statistics distorts the sampling distribution of the test statistic.
- **Evidentiary limit:** Even when a test reports a small p-value or rejects $H_0$, that result does **not** serve as independent confirmation that the selected cells are genuinely slower than the rest of the network, nor does it guarantee nominal Type I error control under data-snooped selection.

### Test 2 — Non-Rejection & Type I Error Mechanics
- **Recorded outcome:** `p = 0.2697`, `reject_h0 = no` (pull exact group means, test statistic, and sample sizes directly from `outputs/part_b_results.txt`).
- **Type I error ($\alpha$) anchored to actual hypotheses:** Type I error is the probability of rejecting $H_0$ when $H_0$ is actually true—evaluated strictly against Test 2's stated null and alternative hypotheses. It is **not** a measure of post-selection bias (which affects selection before testing) and **not** a measure of statistical power.
- **Non-rejection vs. equality:** `reject_h0 = no` means the sample does not provide sufficient evidence to rule out $H_0$ at the chosen significance level. It **must not** be reported as proof that the two groups are operationally equal or have zero SLA difference.

| Test | Primary Risk | What You Can Claim | What You Cannot Claim |
| --- | --- | --- | --- |
| **Test 1** | Post-selection bias (same-sample screening) | Descriptive ranking and screening signal on selected cells | Independent proof that selected cells are genuinely slower |
| **Test 2** | Type II / power limits under non-rejection (`p = 0.2697`, `reject_h0 = no`) | Insufficient evidence to reject $H_0$ in this sample | Proof that compared groups are equal or interchangeable |

## 4. Operational Triage & Audit Handoff
- **Actionable next step:** Treat Part B rankings as a **prioritised audit queue** (verify order volume, dark-store dispatch queues, and rider availability), not standalone causal proof.
- **Cross-file consistency:**
  - Log any guided-run phrasing that overstates Test 1 as confirmation in `agent/verification_log.md` (without editing the original Gemini transcript).
  - Pair Part B bottlenecks with `outputs/part_c_residual_by_cluster.csv`—especially `Andheri` (`+0.9345`, `cause unknown`)—before scoping Part C A/B pilots.