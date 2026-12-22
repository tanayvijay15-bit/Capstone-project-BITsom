# KPI Tree — Blinkit 10-Minute Delivery SLA

- **North Star:** `on_time_pct` = **77.9025%** (orders with `delivery_min <= 10` over `rows_clean` = 8734) — Owner: **Regional Operations Director**
  - **Influencing metrics**
    - `evening_peak_orders / rows_clean` = 2757 / 8734 = **0.3157** (31.57%) — Higher evening-peak share drags `on_time_pct` down because evening queue delays lower on-time rates. — Owner: **Demand & Slot Planning Lead**
    - `fruits_veg_orders / rows_clean` = 1891 / 8734 = **0.2165** (21.65%) — Higher fresh-produce share lowers `on_time_pct` due to extra picking time. — Owner: **Dark Store Picker Operations Lead**
    - `mean_delivery_min` = **8.7362** min — Lowering average delivery time increases the share of orders finishing at or under 10 minutes. — Owner: **Last-Mile Fleet Manager**
    - `rows_clean / distinct_order_dates` = 8734 / 28 = **311.9286** orders/day — Higher daily volume can compress `on_time_pct` if rider and picker capacity do not scale. — Owner: **Capacity Planning Manager**
  - **Guardrails**
    - `on_time_pct_strict` = **65.0905%** (`delivery_min < 10`) — Pushing `on_time_pct` by clustering deliveries right at 10.0 minutes can leave strict under-10-minute performance flat. — Owner: **SLA Governance Lead**
    - `median_delivery_min` = **9.0000** min — Focusing only on tail outliers or fast clusters can mask a rising typical wait time. — Owner: **Operations Analytics Lead**
    - `blank_delivery_min / rows_after_dedupe` = 266 / 9000 = **0.0296** (2.96%) — Rushing logging or dropping telemetry during peaks can inflate apparent on-time rates if missingness is non-random. — Owner: **Data Engineering Lead**

This KPI tree is **descriptive** (it summarises observed performance and ownership), and Part C adds **explanatory/prescriptive** sizing via OLS regression and residual diagnostics.