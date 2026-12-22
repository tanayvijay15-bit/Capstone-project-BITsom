import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import load_and_clean_orders


def summarise_group(df, key_col):
    orders = df.groupby(key_col)["order_id"].count()
    on_time_pct = df.groupby(key_col)["on_time"].mean() * 100.0
    mean_delivery_min = df.groupby(key_col)["delivery_min"].mean()
    out = pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min,
    })
    return out.sort_values(by="on_time_pct", ascending=True)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    clean_df, _, _ = load_and_clean_orders()

    clean_df = clean_df.copy()
    clean_df["cell"] = clean_df["cluster"] + " | " + clean_df["band"]

    cell_all = summarise_group(clean_df, "cell")
    cell_table = cell_all[cell_all["orders"] >= 150].copy()
    band_table = summarise_group(clean_df, "band")
    category_table = summarise_group(clean_df, "category")
    cluster_table = summarise_group(clean_df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    bottleneck_cells = list(cell_table.index[:3])
    bottleneck_mask = clean_df["cell"].isin(bottleneck_cells)
    rest_delivery = clean_df.loc[~bottleneck_mask, "delivery_min"]
    bottleneck_delivery = clean_df.loc[bottleneck_mask, "delivery_min"]

    t1_mean_a, t1_mean_b, t1_t, t1_df, t1_p = welch_test(rest_delivery, bottleneck_delivery)
    t1_reject = bool(t1_p < 0.05)

    thane_delivery = clean_df.loc[clean_df["cluster"] == "Thane", "delivery_min"]
    powai_delivery = clean_df.loc[clean_df["cluster"] == "Powai", "delivery_min"]
    t2_mean_a, t2_mean_b, t2_t, t2_df, t2_p = welch_test(thane_delivery, powai_delivery)
    t2_reject = bool(t2_p < 0.05)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": cell_table.index[0],
        "bottleneck_1_on_time_pct": float(cell_table.iloc[0]["on_time_pct"]),
        "bottleneck_2": cell_table.index[1],
        "bottleneck_2_on_time_pct": float(cell_table.iloc[1]["on_time_pct"]),
        "bottleneck_3": cell_table.index[2],
        "bottleneck_3_on_time_pct": float(cell_table.iloc[2]["on_time_pct"]),
        "fourth_lowest_cell": cell_table.index[3],
        "fourth_lowest_on_time_pct": float(cell_table.iloc[3]["on_time_pct"]),
        "lowest_band": band_table.index[0],
        "lowest_band_on_time_pct": float(band_table.iloc[0]["on_time_pct"]),
        "lowest_category": category_table.index[0],
        "lowest_category_on_time_pct": float(category_table.iloc[0]["on_time_pct"]),
        "lowest_cluster": cluster_table.index[0],
        "lowest_cluster_on_time_pct": float(cluster_table.iloc[0]["on_time_pct"]),
        "bottleneck_orders": int(bottleneck_mask.sum()),
        "test1_mean_a": float(t1_mean_a),
        "test1_mean_b": float(t1_mean_b),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": t1_reject,
        "test2_mean_a": float(t2_mean_a),
        "test2_mean_b": float(t2_mean_b),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": t2_reject,
    }

    ordered_keys = [
        "cells_with_150_or_more",
        "bottleneck_1",
        "bottleneck_1_on_time_pct",
        "bottleneck_2",
        "bottleneck_2_on_time_pct",
        "bottleneck_3",
        "bottleneck_3_on_time_pct",
        "fourth_lowest_cell",
        "fourth_lowest_on_time_pct",
        "lowest_band",
        "lowest_band_on_time_pct",
        "lowest_category",
        "lowest_category_on_time_pct",
        "lowest_cluster",
        "lowest_cluster_on_time_pct",
        "bottleneck_orders",
        "test1_mean_a",
        "test1_mean_b",
        "test1_t",
        "test1_df",
        "test1_p_one_tail",
        "test1_reject_h0",
        "test2_mean_a",
        "test2_mean_b",
        "test2_t",
        "test2_df",
        "test2_p_one_tail",
        "test2_reject_h0",
    ]
    lines = [f"{k} = {fmt(results[k])}" for k in ordered_keys]
    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))