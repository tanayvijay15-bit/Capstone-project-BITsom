# Grounding Pack: Blinkit Delivery SLA Diagnostic

## Fingerprint and Cleaning
- `outputs/fingerprint.txt`: `orders_raw.csv rows = 9060` | `sum of items = 37016` | `sum of store_id = 59229` (`8,734` clean rows).
- SLA boundary (`outputs/part_a_results.txt`): `<= 10` min `77.9025%` vs `< 10` min `65.0905%` (`12.8120` pp gap).

## Bottleneck Cells (`outputs/part_b_cell_table.csv` and `outputs/part_b_results.txt`)
- `Andheri | Evening`: `472` orders, `8.2627%` on-time, mean `13.6377` min
- `Koramangala | Evening`: `484` orders, `30.5785%` on-time, mean `11.8079` min
- `Whitefield | Lunch`: `367` orders, `51.4986%` on-time, mean `10.4741` min
- `Powai | Evening` (4th lowest): `466` orders, `70.1717%` on-time, mean `9.4871` min

## Hypothesis Tests (`outputs/part_b_results.txt`)
- Test 1 (post-selection bias): `mean_a = 8.1374`, `mean_b = 12.0907`, `t = -52.8482`, `df = 1676.2445`, `p_one_tail = 0.0000`, `reject_h0 = yes`.
- Test 2 (non-rejection, not equality): `mean_a = 8.2602`, `mean_b = 8.3104`, `t = -0.6139`, `df = 2882.7790`, `p_one_tail = 0.2697`, `reject_h0 = no`.

## OLS Model and Levers (`outputs/part_c_results.txt` and `outputs/part_c_regression.csv`)
- Full model: `R2 = 0.6792` (`evening_peak = 2.7852`, `riders = 0.2662`).
- Final model (`n = 8734`): `R2 = 0.6790` (`intercept = 2.4396`, `items = 0.3472`, `distance_km = 2.0674`, `evening_peak = 2.5454`, `fruits_veg = 1.5656`; all `p = 0.0000`).
- 4-week model-implied savings: `shorter_radius_0_5km` (`9,028.5037` min), `evening_peak_capacity` (`7,017.7456` min), `fruits_veg_picking` (`2,960.5123` min).

## Cluster Residuals (`outputs/part_c_residual_by_cluster.csv`)
- `Andheri`: `+0.9345` (`cause unknown`) | `Koramangala`: `+0.3145` | `Whitefield`: `+0.1895` | `Powai`: `-0.4657` | `HSR Layout`: `-0.4916` | `Thane`: `-0.4986`
