# Blinkit Delivery SLA Diagnostic

Synthetic quick-commerce operations decision pack for BITSoM (Business Analytics with Gen & Agentic AI). All data is generated locally from `generate_data.py`; no real Blinkit data is used.

## Fingerprint
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229

## Run Order (from repository root)
Always run from the repository root (`blinkit-delivery-sla-diagnostic`), never from inside `code/`:
1. `python generate_data.py`
2. `python code/part_a.py`
3. `python code/part_b.py`
4. `python code/part_c.py`

## Why the Pinned Cleaning Rules Are Reasonable
- **Duplicates dropped (keeping first):** Removes 60 exact duplicate rows so repeated extracts do not double-count orders.
- **Blank `delivery_min` dropped:** Removes 266 unrecorded delivery times rather than fabricating SLA outcomes.
- **Impossible `delivery_min` (> 90) replaced:** Replaces 23 typing errors with `median_valid_delivery` (9.0000), computed on de-duplicated valid rows before any replacement.
- **Impossible `distance_km` (> 10) replaced:** Replaces 42 unit/typing errors with `median_valid_distance` (1.8000), computed on de-duplicated valid rows before any replacement.
- **Cluster & category standardisation:** Collapses 17 cluster spellings to 6 and 10 category spellings to 5 so group metrics are not split by casing or spacing.

## AI-Help Note
Code structure for `code/part_a.py`, `code/part_b.py`, and `code/part_c.py` was drafted and debugged with AI assistance; all scripts were executed locally and every reported number comes from committed `outputs/` files. Do not commit `data/`, images, or PDFs.