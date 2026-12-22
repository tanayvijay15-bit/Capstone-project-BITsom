# Verification Log

| claim from run_1.md | source file | expected value | verdict |
|---|---|---|---|
| Clean orders equal 8734 | outputs/part_a_results.txt | rows_clean = 8734 | pending_check |
| On-time SLA rate is 77.9025% | outputs/part_a_results.txt | on_time_pct = 77.9025 | pending_check |
| Worst cell is Andheri \| Evening at 8.2627% | outputs/part_b_results.txt | bottleneck_1 = Andheri \| Evening, bottleneck_1_on_time_pct = 8.2627 | pending_check |
| Thane vs Powai test does not reject H0 | outputs/part_b_results.txt | test2_reject_h0 = no (test2_p_one_tail = 0.2697) | pending_check |
| Final OLS R2 is 0.6790 | outputs/part_c_results.txt | model_r2 = 0.6790 | pending_check |
| Andheri has the highest mean residual (0.9345) | outputs/part_c_results.txt | top_residual_cluster = Andheri, top_residual_cluster_mean = 0.9345 | pending_check |

## Defects Found Across Runs
1. **Baseline run:** Check for any invented metrics, missing strict-vs-standard boundary context, or unstated causes after pasting the verbatim reply.
2. **Guided run:** Check for any rounding drift, missing Test 2 / residual caveats, or overclaims after pasting the verbatim reply.

## Comparison
The baseline run lacked grounded figures and exposed the response to invented operational claims or omitted caveats. Run 1 anchored on the committed Part A–C metrics and kept uncertainty explicit where causal proof is missing. Both runs still require manual verification against `outputs/` before committing to fleet changes.