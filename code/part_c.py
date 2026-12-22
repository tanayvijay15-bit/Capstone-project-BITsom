import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import load_and_clean_orders

PREDICTORS = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order",
]
FINAL_PREDICTORS = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
]


def predict_row(row, coefs):
    return (
        coefs["intercept"]
        + coefs["items"] * row["items"]
        + coefs["distance_km"] * row["distance_km"]
        + coefs["evening_peak"] * row["evening_peak"]
        + coefs["fruits_veg"] * row["fruits_veg"]
    )


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    clean_df, metrics_a, _ = load_and_clean_orders()

    corr_mat = clean_df[PREDICTORS].corr()
    corr_riders_evening_peak = float(corr_mat.loc["riders_per_open_order", "evening_peak"])
    corr_items_distance = float(corr_mat.loc["items", "distance_km"])

    full_table, full_r2, _ = ols_report(clean_df[PREDICTORS], clean_df["delivery_min"])
    full_model_r2 = float(full_r2)
    full_model_coef_evening_peak = float(full_table.loc["evening_peak", "coef"])
    full_model_coef_riders = float(full_table.loc["riders_per_open_order", "coef"])

    final_table, final_r2, model_n = ols_report(clean_df[FINAL_PREDICTORS], clean_df["delivery_min"])
    row_order = ["intercept"] + FINAL_PREDICTORS
    final_table_ordered = final_table.loc[row_order].copy()
    final_table_ordered.to_csv(
        "outputs/part_c_regression.csv",
        index_label="term",
        float_format="%.4f",
    )

    coefs = {term: float(final_table_ordered.loc[term, "coef"]) for term in row_order}

    clean_df = clean_df.copy()
    clean_df["prediction"] = clean_df.apply(lambda r: predict_row(r, coefs), axis=1)
    clean_df["residual"] = clean_df["delivery_min"] - clean_df["prediction"]

    residual_by_cluster = (
        clean_df.groupby("cluster")["residual"]
        .mean()
        .reset_index()
        .sort_values(by="residual", ascending=False)
    )
    residual_by_cluster.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index=False,
        float_format="%.4f",
    )

    flagged = sorted(
        residual_by_cluster.loc[residual_by_cluster["residual"] > 0.5, "cluster"].tolist()
    )
    clusters_flagged_str = "; ".join(flagged) if flagged else "none"

    top_residual_cluster = str(residual_by_cluster.iloc[0]["cluster"])
    top_residual_cluster_mean = float(residual_by_cluster.iloc[0]["residual"])

    fixes = [
        ("evening_peak_capacity", float(coefs["evening_peak"] * metrics_a["evening_peak_orders"])),
        ("fruits_veg_picking", float(coefs["fruits_veg"] * metrics_a["fruits_veg_orders"])),
        ("shorter_radius_0_5km", float(coefs["distance_km"] * 0.5 * model_n)),
    ]
    fixes_ranked = sorted(fixes, key=lambda x: x[1], reverse=True)

    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": full_model_r2,
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,
        "model_n": int(model_n),
        "model_r2": float(final_r2),
        "coef_intercept": float(final_table_ordered.loc["intercept", "coef"]),
        "p_intercept": float(final_table_ordered.loc["intercept", "p_value"]),
        "coef_items": float(final_table_ordered.loc["items", "coef"]),
        "p_items": float(final_table_ordered.loc["items", "p_value"]),
        "coef_distance_km": float(final_table_ordered.loc["distance_km", "coef"]),
        "p_distance_km": float(final_table_ordered.loc["distance_km", "p_value"]),
        "coef_evening_peak": float(final_table_ordered.loc["evening_peak", "coef"]),
        "p_evening_peak": float(final_table_ordered.loc["evening_peak", "p_value"]),
        "coef_fruits_veg": float(final_table_ordered.loc["fruits_veg", "coef"]),
        "p_fruits_veg": float(final_table_ordered.loc["fruits_veg", "p_value"]),
        "fix_rank_1": fixes_ranked[0][0],
        "fix_rank_1_minutes_saved": fixes_ranked[0][1],
        "fix_rank_2": fixes_ranked[1][0],
        "fix_rank_2_minutes_saved": fixes_ranked[1][1],
        "fix_rank_3": fixes_ranked[2][0],
        "fix_rank_3_minutes_saved": fixes_ranked[2][1],
        "clusters_flagged_residual_gt_0_5": clusters_flagged_str,
        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean,
    }

    ordered_keys = [
        "corr_riders_evening_peak",
        "corr_items_distance",
        "full_model_r2",
        "full_model_coef_evening_peak",
        "full_model_coef_riders",
        "model_n",
        "model_r2",
        "coef_intercept",
        "p_intercept",
        "coef_items",
        "p_items",
        "coef_distance_km",
        "p_distance_km",
        "coef_evening_peak",
        "p_evening_peak",
        "coef_fruits_veg",
        "p_fruits_veg",
        "fix_rank_1",
        "fix_rank_1_minutes_saved",
        "fix_rank_2",
        "fix_rank_2_minutes_saved",
        "fix_rank_3",
        "fix_rank_3_minutes_saved",
        "clusters_flagged_residual_gt_0_5",
        "top_residual_cluster",
        "top_residual_cluster_mean",
    ]
    lines = [f"{k} = {fmt(results[k])}" for k in ordered_keys]
    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))