# Part C Findings — OLS Diagnostics, Lever Assumptions & A/B Pilot Design

## 1. Scope & Data Grounding
This note summarises the Part C regression layer, cluster residual diagnostics, operational lever assumptions, and proposed A/B pilot design for the synthetic Blinkit 10-minute delivery SLA dataset (`outputs/fingerprint.txt`). Every numeric value cited here comes from committed `outputs/` files (`outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, `outputs/part_c_residual_by_cluster.csv`). No causal ROI or live Blinkit savings are claimed.

## 2. OLS Fit & Residual Diagnostic
- **Model fit:** `R² = 0.6790` (observational fit from `outputs/part_c_results.txt` / `outputs/part_c_regression.csv`). Copy exact full-vs-final model statistics, coefficients, and standard errors verbatim from those files when updating appendices.
- **Residual diagnostic across all 6 clusters (`outputs/part_c_residual_by_cluster.csv`):**

| Cluster | Mean Residual (min) | Direction vs. `0` | Diagnostic Note |
| --- | --- | --- | --- |
| `Andheri` | `+0.9345` | Slower than model | **`cause unknown`** — primary root-cause audit target |
| `Koramangala` | `+0.3145` | Slower than model | Moderate positive residual |
| `Whitefield` | `+0.1895` | Slower than model | Slight positive residual |
| `Powai` | `-0.4657` | Faster than model | Negative residual |
| `HSR Layout` | `-0.4916` | Faster than model | Negative residual |
| `Thane` | `-0.4986` | Faster than model | Negative residual |

- **Interpretation limit:** Because `Andheri` retains a `+0.9345` min unexplained residual after conditioning on the model's predictors, unmeasured local factors (such as micro-zone traffic, dark-store layout, or dispatch queuing) cannot be ruled out. Do not treat the OLS specification as a complete causal model of delivery time.

## 3. Model-Implied Lever Estimates & Underlying Assumptions
The three candidate operational levers are **model-implied 4-week estimates**, not realised savings or guaranteed causal outcomes:

| Lever Key | Model-Implied 4-Week Savings (min) | Core Assumptions Required for This Estimate to Hold |
| --- | --- | --- |
| `shorter_radius_0_5km` | `9,028.5037` | Distance coefficient reflects a causal effect rather than unobserved density; shortening radius does not cause order cancellations, basket shrinkage, or demand deflection to adjacent dark stores; delivery mix stays stationary. |
| `evening_peak_capacity` | `7,017.7456` | Evening-band congestion effect can be reduced proportionally by adding picker/rider capacity; no diminishing returns, idle-time cost spikes, or handoff bottlenecks emerge inside the dark store. |
| `fruits_veg_picking` | `2,960.5123` | Fresh-produce picking penalty is driven by pick-path/handling friction rather than supplier stockouts or substitution calls; SKU-level process changes do not slow down non-produce order picking. |

**Cross-cutting assumptions:** All three estimates assume linear additivity, stationary demand and weather distributions, unchanged routing rules, and zero capacity cannibalisation across adjacent time bands or clusters.

## 4. A/B Pilot Experiment Design (Before Any Rollout)
Because the dataset is synthetic and all OLS/lever outputs are observational, validate any selected lever through a controlled pilot before scaling:

- **Randomisation unit:** Randomise at the **dark-store × time-band** or **cluster-level switchback** unit (rather than individual orders) so that store queues, shared pickers, and pooled rider fleets do not mix treatment and control inside the same shift.
- **Spillover risks & mitigation:**
  - *Cross-store/rider spillover:* Tightening radius (`shorter_radius_0_5km`) or shifting riders during evening peaks can push volume onto neighbouring stores or starve adjacent bands. Mitigate by using geographically separated dark stores or temporal switchbacks with a short washout window between periods.
  - *Demand cannibalisation:* Monitor neighbouring control zones for unusual order-volume spikes during treatment windows.
- **Sample-size & power considerations:** Before launch, compute required store-days/orders using baseline variance from `outputs/part_b_cell_table.csv` (or live pilot logs), setting $\alpha = 0.05$ (two-sided), target power $1 - \beta = 0.80$, and a minimum detectable effect (MDE) tied to operational value (for example, meaningful shift in `<= 10` min SLA compliance or mean `delivery_min`). Account for intra-cluster correlation (design effect) when randomising at the store or switchback level.
- **Test duration:** Run for at least **2 to 4 full weekly cycles** (14–28 days) to capture weekday vs. weekend and peak vs. off-peak variation, avoid novelty effects, and prevent stopping early on noisy daily fluctuations.
- **Metrics framework:**
  - *Primary metrics:* `<= 10` min SLA compliance rate (`on_time_pct`), mean `delivery_min` (with `p90`/`p95` tail latency check).
  - *Secondary & guardrail metrics:* Pick/pack time, dispatch wait time, rider utilisation, order cancellation rate, customer complaints/refunds, and cost per delivered order.
- **Success (go/no-go) criteria:** Pre-register thresholds prior to launch—scale only if primary SLA metrics improve statistically and practically without breaching guardrail metrics (cancellations, cost per order, or spillover into adjacent control bands). Hold rollout on `Andheri` (`+0.9345` min residual) until `cause unknown` is diagnosed operationally.
## Grounded Audit & Escalation Notes (Synthetic Data)
- **Model scope:** Final OLS (
 = 8,734, R2 = 0.6790) is correlational on synthetic data; treat 4-week savings (shorter_radius_0_5km = 9,028.5037, vening_peak_capacity = 7,017.7456, ruits_veg_picking = 2,960.5123 min) as model-implied projections, not causal ROI.
- **Cluster residuals (outputs/part_c_residual_by_cluster.csv):** Andheri (+0.9345, cause unknown), Koramangala (+0.3145), Whitefield (+0.1895), Powai (-0.4657), HSR Layout (-0.4916), Thane (-0.4986).
- **Escalation hold:** Do not approve fleet or budget escalation for Andheri until the +0.9345-minute residual root cause is verified.
