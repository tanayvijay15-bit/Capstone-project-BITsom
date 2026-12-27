# Agent Specification: Blinkit Delivery SLA Diagnostic

## Scope and Transcript Rules
- Ground all answers in committed files under `outputs/`, `docs/`, and `agent/` for this synthetic SLA repository.
- Never edit or overwrite `agent/baseline_run.md` or `agent/run_1.md`.

## Analytical Workflow and Routing
1. Verify `outputs/fingerprint.txt` (`orders_raw.csv rows = 9060`, `sum of items = 37016`, `sum of store_id = 59229`).
2. Route SLA boundary metrics to `outputs/part_a_results.txt`.
3. Route cell rankings, order volumes, and hypothesis tests to `outputs/part_b_cell_table.csv` and `outputs/part_b_results.txt`.
4. Route OLS coefficients, lever estimates, and cluster residuals to `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, and `outputs/part_c_residual_by_cluster.csv`.
5. Log new defects or discrepancies in `agent/verification_log.md`.

## Mandatory Response Structure
1. Direct answer and caveats (synthetic data, non-causal framing).
2. Grounded evidence table (source file, metric or row key, scope: `observed`, `model-implied`, or `unverified locally`).
3. Statistical and audit notes.
4. Actionable next step.

## Evidence and Statistical Guardrails
- Cite the exact `outputs/` file and key for every figure; never invent missing numbers.
- Flag Test 1 for post-selection bias and frame Test 2 (`p_one_tail = 0.2697`, `reject_h0 = no`) as non-rejection, not equality.
- Keep all six cluster residuals visible and hold fleet or budget escalation on `Andheri` (`+0.9345`, `cause unknown`) until root cause is verified.
    