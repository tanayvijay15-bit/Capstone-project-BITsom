# Grounding Pack

## Grounding Data
1. `rows_clean` = 8734 (`outputs/part_a_results.txt`)
2. `on_time_pct` = 77.9025 (`outputs/part_a_results.txt`)
3. `on_time_pct_strict` = 65.0905 (`outputs/part_a_results.txt`)
4. `bottleneck_1` = `Andheri | Evening` at 8.2627% (`outputs/part_b_results.txt`)
5. `bottleneck_2` = `Koramangala | Evening` at 30.5785% (`outputs/part_b_results.txt`)
6. `bottleneck_3` = `Whitefield | Lunch` at 51.4986% (`outputs/part_b_results.txt`)
7. `test1_p_one_tail` = 0.0000, `test1_reject_h0` = `yes` (`outputs/part_b_results.txt`)
8. `test2_p_one_tail` = 0.2697, `test2_reject_h0` = `no` (`outputs/part_b_results.txt`)
9. `model_r2` = 0.6790 (`outputs/part_c_results.txt`)
10. Fix minutes saved: `shorter_radius_0_5km` = 9028.5037, `evening_peak_capacity` = 7017.7456, `fruits_veg_picking` = 2960.5123 (`outputs/part_c_results.txt`)
11. `clusters_flagged_residual_gt_0_5` = `Andheri` (`top_residual_cluster_mean` = 0.9345) (`outputs/part_c_results.txt`)

## Decision Guidelines
- Rank fixes using both minutes saved and operational feasibility/residual diagnostics.
- Treat `test2_reject_h0 = no` as insufficient evidence of a difference, not proof of equality.
- Never claim causation from observational OLS coefficients alone.
- Require a controlled A/B test before permanent fleet expansion.

## Guardrails
- Do not output numbers outside this grounding pack without arithmetic from committed files.
- State `cause unknown` for unmeasured drivers.
- Never include or paste PII into any cloud chat assistant.