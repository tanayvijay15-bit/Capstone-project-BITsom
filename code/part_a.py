import sys
sys.path.insert(0, ".")

import os
import numpy as np
import pandas as pd
from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

CLUSTER_MAP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def standardise_cluster(val):
    if pd.isna(val):
        return val
    key = " ".join(str(val).strip().lower().split())
    return CLUSTER_MAP.get(key, str(val).strip())


def standardise_category(val):
    if pd.isna(val):
        return val
    cleaned = " ".join(str(val).strip().lower().split())
    cleaned = cleaned.replace(" and ", " & ")
    return cleaned.title()


def extract_hour(ts):
    return int(str(ts)[11:13])


def map_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def load_and_clean_orders(raw_path="data/orders_raw.csv"):
    raw_df = load_csv(raw_path)
    raw_rows = int(len(raw_df))

    fingerprint_lines = [
        f"orders_raw.csv rows = {int(len(raw_df))}",
        f"sum of items = {int(raw_df['items'].sum())}",
        f"sum of store_id = {int(raw_df['store_id'].sum())}",
    ]

    dedup_df = drop_exact_duplicates(raw_df).copy()
    rows_after_dedupe = int(len(dedup_df))
    duplicate_rows = int(raw_rows - rows_after_dedupe)

    blank_delivery_min = int(dedup_df["delivery_min"].isna().sum())
    impossible_delivery = int((dedup_df["delivery_min"] > 90).sum())
    impossible_distance = int((dedup_df["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(dedup_df["cluster"])
    distinct_category_spellings_before = count_distinct(dedup_df["category"])

    dedup_df["cluster"] = dedup_df["cluster"].map(standardise_cluster)
    dedup_df["category"] = dedup_df["category"].map(standardise_category)
    distinct_cluster_after = count_distinct(dedup_df["cluster"])
    distinct_category_after = count_distinct(dedup_df["category"])

    valid_delivery = dedup_df.loc[dedup_df["delivery_min"] <= 90, "delivery_min"]
    valid_distance = dedup_df.loc[dedup_df["distance_km"] <= 10, "distance_km"]
    median_valid_delivery = float(valid_delivery.median())
    median_valid_distance = float(valid_distance.median())

    dedup_df.loc[dedup_df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    dedup_df.loc[dedup_df["distance_km"] > 10, "distance_km"] = median_valid_distance

    clean_df = dedup_df.dropna(subset=["delivery_min"]).copy()
    rows_clean = int(len(clean_df))

    clean_df["order_date"] = pd.to_datetime(clean_df["order_ts"]).dt.normalize()
    clean_df["order_hour"] = clean_df["order_ts"].map(extract_hour)
    clean_df["band"] = clean_df["order_hour"].map(map_band)
    clean_df["on_time"] = np.where(clean_df["delivery_min"] <= 10, 1, 0)
    clean_df["on_time_strict"] = np.where(clean_df["delivery_min"] < 10, 1, 0)
    clean_df["fruits_veg"] = np.where(clean_df["category"] == "Fruits & Vegetables", 1, 0)
    clean_df["evening_peak"] = np.where(clean_df["band"] == "Evening", 1, 0)

    metrics = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": count_distinct(clean_df["order_date"]),
        "orders_mumbai": int((clean_df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((clean_df["city"] == "Bengaluru").sum()),
        "on_time_pct": float(clean_df["on_time"].mean() * 100.0),
        "on_time_pct_strict": float(clean_df["on_time_strict"].mean() * 100.0),
        "mean_delivery_min": float(clean_df["delivery_min"].mean()),
        "median_delivery_min": float(clean_df["delivery_min"].median()),
        "fruits_veg_orders": int(clean_df["fruits_veg"].sum()),
        "evening_peak_orders": int(clean_df["evening_peak"].sum()),
    }
    return clean_df, metrics, fingerprint_lines


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    clean_df, metrics, fingerprint_lines = load_and_clean_orders()

    with open("outputs/fingerprint.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(fingerprint_lines) + "\n")

    ordered_keys = [
        "raw_rows",
        "duplicate_rows",
        "rows_after_dedupe",
        "blank_delivery_min",
        "impossible_delivery",
        "impossible_distance",
        "distinct_cluster_spellings_before",
        "distinct_category_spellings_before",
        "distinct_cluster_after",
        "distinct_category_after",
        "median_valid_delivery",
        "median_valid_distance",
        "rows_clean",
        "distinct_order_dates",
        "orders_mumbai",
        "orders_bengaluru",
        "on_time_pct",
        "on_time_pct_strict",
        "mean_delivery_min",
        "median_delivery_min",
        "fruits_veg_orders",
        "evening_peak_orders",
    ]
    result_lines = [f"{k} = {fmt(metrics[k])}" for k in ordered_keys]
    with open("outputs/part_a_results.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(result_lines) + "\n")

    print("\n".join(fingerprint_lines))
    print("\n".join(result_lines))