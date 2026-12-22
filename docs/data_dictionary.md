# Data Dictionary — `data/orders_raw.csv`

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Order identifier | Integer ID | Order Platform Team | Duplicate rows planted: 60 exact duplicate rows removed (`raw_rows` = 9060, `rows_after_dedupe` = 9000). |
| orders_raw | store_id | Serving dark store | Integer ID (1–12) | Store Network Team | Unmapped or retired store IDs could misassign city/cluster rollups if master tables drift. |
| orders_raw | cluster | Dark-store cluster | Text (6 standard clusters) | Regional Ops Team | Inconsistent spellings planted: 17 distinct raw spellings before cleaning, 6 after. |
| orders_raw | city | Operating city | `Mumbai`, `Bengaluru` | Regional Ops Team | Casing or whitespace variants could split city counts (`orders_mumbai` = 4349, `orders_bengaluru` = 4385). |
| orders_raw | category | Product category | Text (5 standard categories) | Merchandising Team | Inconsistent spellings planted: 10 distinct raw spellings before cleaning, 5 after. |
| orders_raw | order_ts | Order placement timestamp | `YYYY-MM-DD HH:MM:SS` | Order Platform Team | Malformed timestamps or timezone shifts would break `order_hour` and `band` assignment. |
| orders_raw | items | Item count in order | Positive integer | Checkout Team | Extreme basket counts can skew picking-time estimates if unvalidated. |
| orders_raw | distance_km | Customer distance from store | km (float) | Geo & Dispatch Team | Impossible values planted: 42 rows with `distance_km > 10` replaced with `median_valid_distance` = 1.8000. |
| orders_raw | riders_per_open_order | Riders online per open order | Ratio (float) | Fleet Ops Team | Strongly collinear with `evening_peak` (`corr_riders_evening_peak` = -0.9607); endogenous to demand. |
| orders_raw | delivery_min | Order-to-delivery duration | Minutes (integer/blank) | Last-Mile Telemetry Team | 266 blank rows dropped and 23 impossible values (`> 90`) replaced with `median_valid_delivery` = 9.0000. |