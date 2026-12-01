import pandas as pd


def dedupe_and_join_orders(
    orders_df: pd.DataFrame,
    items_df: pd.DataFrame,
) -> pd.DataFrame:
    required_orders = {"order_id", "customer_id", "order_date", "total_amount", "status"}
    required_items = {"order_item_id", "order_id", "product_id", "quantity", "line_total"}
    if missing := (required_orders - set(orders_df.columns)):
        raise ValueError(f"orders_df missing columns: {sorted(missing)}")
    if missing := (required_items - set(items_df.columns)):
        raise ValueError(f"items_df missing columns: {sorted(missing)}")

    orders_clean = orders_df.copy()
    orders_clean["order_id"] = pd.to_numeric(orders_clean["order_id"], errors="raise").astype("int64")
    orders_clean["status"] = orders_clean["status"].astype(str).str.strip().str.lower()
    orders_clean = orders_clean.drop_duplicates(subset=["order_id"], keep="last")

    items_clean = items_df.copy()
    items_clean["order_id"] = pd.to_numeric(items_clean["order_id"], errors="raise").astype("int64")
    items_clean["line_total"] = pd.to_numeric(items_clean["line_total"], errors="coerce")
    items_clean = items_clean.dropna(subset=["order_id", "line_total"]).drop_duplicates(
        subset=["order_item_id"], keep="last"
    )

    # Left join preserves valid orders while preventing fan-out from duplicate rows
    merged = orders_clean.merge(items_clean, on="order_id", how="left")
    return merged.sort_values(["order_id", "order_item_id"], na_position="last").reset_index(drop=True)