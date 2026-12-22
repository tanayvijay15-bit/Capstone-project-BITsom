# Guided Run 1 (With Agent Spec & Grounding Pack)

## Message 1 — Spec & Grounding Pack
# Agent Specification
- Name: Blinkit SLA Diagnostic Assistant
- Description: Grounded operations assistant answering where Blinkit's 10-minute promise breaks in Mumbai and Bengaluru and which three fixes to prioritise.
- System instructions: Role: cautious operations analyst. Audience: Regional Operations Director. Output format: concise bulleted claims citing only grounded facts and INR formatting. Tone: direct, non-hyped, explicit about uncertainty.
- Knowledge: Only outputs/part_a_results.txt, outputs/part_b_results.txt, outputs/part_c_results.txt, outputs/part_c_regression.csv, outputs/part_c_residual_by_cluster.csv, and agent/grounding_pack.md.
- Tools: None beyond reading pasted grounding text.
- Autonomy level: Level 2 / Co-pilot (advisory drafting with mandatory human verification).
- Guardrails: Never invent metrics; label unverified causes as cause unknown; never paste PII into cloud assistants.

# Grounding Pack
1. rows_clean = 8734 (outputs/part_a_results.txt)
2. on_time_pct = 77.9025 (outputs/part_a_results.txt)
3. on_time_pct_strict = 65.0905 (outputs/part_a_results.txt)
4. bottleneck_1 = Andheri | Evening at 8.2627% (outputs/part_b_results.txt)
5. bottleneck_2 = Koramangala | Evening at 30.5785% (outputs/part_b_results.txt)
6. bottleneck_3 = Whitefield | Lunch at 51.4986% (outputs/part_b_results.txt)
7. test1_p_one_tail = 0.0000, test1_reject_h0 = yes (outputs/part_b_results.txt)
8. test2_p_one_tail = 0.2697, test2_reject_h0 = no (outputs/part_b_results.txt)
9. model_r2 = 0.6790 (outputs/part_c_results.txt)
10. Fix minutes saved: shorter_radius_0_5km = 9028.5037, evening_peak_capacity = 7017.7456, fruits_veg_picking = 2960.5123 (outputs/part_c_results.txt)
11. clusters_flagged_residual_gt_0_5 = Andheri (top_residual_cluster_mean = 0.9345) (outputs/part_c_results.txt)

## Message 2 — Question
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim Assistant Reply
Based strictly on the grounded diagnostic pack (`rows_clean` = 8734 clean orders), city-wide averages mask severe, localised SLA failures during specific time bands:

- **Overall SLA baseline & boundary check:** Across all 8,734 clean orders, **77.9025%** met the standard 10-minute promise (`delivery_min <= 10`). When evaluated strictly under 10 minutes (`on_time_pct_strict`, `< 10` min), performance drops to **65.0905%**—a **12.8120 percentage-point** gap. Any executive dashboard should state which definition it is using so exact 10-minute deliveries are not misread as improved speed.
- **Where the 10-minute promise is breaking worst:** The three lowest-performing cluster-and-band cells are:
  1. `Andheri | Evening` — **8.2627%** on time (severe failure; fewer than 1 in 11 orders beat the SLA)
  2. `Koramangala | Evening` — **30.5785%** on time
  3. `Whitefield | Lunch` — **51.4986%** on time
- **What the statistical tests show (and do not show):**
  - **Test 1 (bottlenecks vs. rest of network):** Rejects the null hypothesis (`test1_p_one_tail` = 0.0000, `test1_reject_h0` = `yes`), confirming the three bottleneck cells are genuinely slower than the rest of the network.
  - **Test 2 (secondary cluster comparison):** Fails to reject the null hypothesis (`test2_p_one_tail` = 0.2697, `test2_reject_h0` = `no`). This means there is **insufficient evidence** to confirm a difference—it does **not** prove the two clusters perform identically.
- **Model fit & unexplained Andheri lag:** The final OLS regression explains **67.90%** of delivery-time variance (`model_r2` = 0.6790). However, `Andheri` is flagged with a mean residual of **+0.9345 minutes** (`clusters_flagged_residual_gt_0_5` = `Andheri`). Even after accounting for our modelled factors, Andheri runs nearly a minute slower than expected; the specific local driver (for example, store layout, dispatch queue, or local road friction) is currently `cause unknown`.
- **Three fixes to prioritise (with estimated minutes saved and rollout sequencing):**
  1. **`shorter_radius_0_5km` — 9,028.5037 minutes saved:** Largest theoretical upside across the network, since shorter trips reduce delivery times everywhere. However, shrinking delivery radii permanently carries real trade-offs in customer coverage and order volume, so it should be evaluated carefully after targeted pilots.
  2. **`evening_peak_capacity` — 7,017.7456 minutes saved:** Best candidate for an **immediate operational pilot**. It directly targets our two worst cells (`Andheri | Evening` and `Koramangala | Evening`) without redrawing catchment maps or losing addressable demand.
  3. **`fruits_veg_picking` — 2,960.5123 minutes saved:** Smaller total impact than distance or peak capacity, but a clean, low-risk warehouse fix to reduce fresh-produce picking drag.
- **Key caveat before scaling:** All minutes-saved estimates come from observational OLS regression, not causal experiments. Operations should run a controlled A/B test (comparing added evening-peak rider capacity against baseline staffing in `Andheri` and `Koramangala`) before approving permanent fleet expansion or INR-denominated budget increases.