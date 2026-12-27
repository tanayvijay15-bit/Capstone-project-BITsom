# Verification Log

| claim from run_1.md | source file | expected value | verdict |
|---|---|---|---|
| Clean orders equal 8734 | outputs/part_a_results.txt | rows_clean = 8734 | supported |
| Overall on-time SLA rate (`<= 10` min) is 77.9025% | outputs/part_a_results.txt | on_time_pct = 77.9025 | supported |
| Strict under-10-min SLA rate is 65.0905% | outputs/part_a_results.txt | on_time_pct_strict = 65.0905 | supported |
| Boundary gap (`on_time_pct - on_time_pct_strict`) is 12.8120 pp | outputs/part_a_results.txt | 77.9025 - 65.0905 = 12.8120 | supported |
| Worst cell is `Andheri \| Evening` at 8.2627% | outputs/part_b_results.txt | bottleneck_1 = Andheri \| Evening, bottleneck_1_on_time_pct = 8.2627 | supported |
| Second bottleneck is `Koramangala \| Evening` at 30.5785% | outputs/part_b_results.txt | bottleneck_2 = Koramangala \| Evening, bottleneck_2_on_time_pct = 30.5785 | supported |
| Third bottleneck is `Whitefield \| Lunch` at 51.4986% | outputs/part_b_results.txt | bottleneck_3 = Whitefield \| Lunch, bottleneck_3_on_time_pct = 51.4986 | supported |
| Test 1 rejects H0 (`p` = 0.0000) | outputs/part_b_results.txt | test1_p_one_tail = 0.0000, test1_reject_h0 = yes | supported |
| Test 2 fails to reject H0 (`p` = 0.2697) and does not prove equality | outputs/part_b_results.txt | test2_p_one_tail = 0.2697, test2_reject_h0 = no | supported |
| Final OLS R2 is 0.6790 | outputs/part_c_results.txt | model_r2 = 0.6790 | supported |
| Fix minutes saved match Part C output | outputs/part_c_results.txt | shorter_radius_0_5km = 9028.5037, evening_peak_capacity = 7017.7456, fruits_veg_picking = 2960.5123 | supported |
| `Andheri` flagged with mean residual +0.9345 min | outputs/part_c_results.txt | top_residual_cluster = Andheri, top_residual_cluster_mean = 0.9345 | supported |

## Defects Found Across Runs
1. **Baseline run (ungrounded hallucinations & missing quantification):** Although the unguided answer sounded reasonable on first read, it invented/assumed several neighbourhoods (`Bandra`, `Lower Parel`, `Indiranagar`, `HSR Layout`) that are not our actual bottlenecks, completely missed the `Whitefield | Lunch` midday issue, omitted the `<= 10` vs. `< 10` SLA boundary gap, and provided zero hypothesis tests or quantified minutes saved.
2. **Guided run (minor omitted caveats & secondary detail):** Every number cited in Run 1 matched `outputs/` accurately down to four decimal places, and it respected the `cause unknown` and A/B test guardrails. However, it left out two secondary details from `outputs/part_b_results.txt`—namely the **18.6731 pp** gap between 3rd-place `Whitefield | Lunch` (51.4986%) and 4th-place `Powai | Evening` (70.1717%), and the **selection bias** in Test 1 caused by picking the three worst cells after inspecting the data. It also skipped naming `Thane` and `Powai` explicitly in the Test 2 summary because the grounding pack only listed the p-value.

## Comparison
Comparing the baseline and guided runs highlights why strict grounding is non-negotiable for operations analytics. Without the spec and grounding pack, the baseline chat relied on generic metro quick-commerce intuition, pulled in unsupported localities, and could not rank fixes quantitatively or test whether delays were statistically real. With the grounding pack, Run 1 stayed accurate across all twelve checked claims, separated correlational OLS estimates from causal proof, and flagged `Andheri`'s unexplained `+0.9345`-minute residual honestly as `cause unknown`. Even so, human review remained essential to catch secondary omissions like Test 1 selection bias, the `Powai | Evening` 4th-place gap, and the missing cluster names for Test 2.

## Guided-Run Test 1 Overclaim Defect (`agent/run_1.md`)
- **Defect:** Separate from general selection-bias notes, the guided run overstates Test 1 (`t = -52.8482`, `p_one_tail = 0.0000`, `reject_h0 = yes`) as proof of structural inferiority after selecting the worst cells on the same dataset.
- **Required framing:** Treat Test 1 as descriptive screening only, keep Test 2 (`p_one_tail = 0.2697`, `reject_h0 = no`) as non-rejection, and leave `agent/baseline_run.md` and `agent/run_1.md` untouched.