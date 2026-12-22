To: Regional Operations Director, Blinkit
Subject: 10-Minute SLA Diagnostic — Where Delays Cluster and First Actions

**Problem:** City-wide SLA reporting masks sharp regional drops in Bengaluru and Mumbai (`on_time_pct` = 77.9025% across 8734 clean orders, vs. `on_time_pct_strict` = 65.0905%).

**Challenge:** Raw extracts contained 60 duplicates, 266 blank delivery times, and impossible values (23 delivery times, 42 distances) requiring pinned cleaning. Statistically, `riders_per_open_order` duplicates `evening_peak` (`corr_riders_evening_peak` = -0.9607), and `Andheri` retains a +0.9345-minute mean residual (`model_r2` = 0.6790), so cause unknown for unmeasured queue effects.

**Resolution:** Address `evening_peak_capacity` (7017.7456 minutes saved; `Andheri | Evening` at 8.2627% and `Koramangala | Evening` at 30.5785%), `fruits_veg_picking` (2960.5123 minutes saved; 62.8239% on-time), and evaluate `shorter_radius_0_5km` (9028.5037 minutes saved) only after checking catchment costs. A caveat that could reverse priority is if evening delays stem from non-rider bottlenecks (cause unknown until tested). Next step: launch a 2-week evening-peak rider A/B pilot in `Andheri` and `Koramangala`, owned by Last-Mile Fleet Manager, starting 2026-12-28.