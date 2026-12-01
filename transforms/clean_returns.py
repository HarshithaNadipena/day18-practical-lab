import pandas as pd


def clean_returns(returns_df: pd.DataFrame) -> pd.DataFrame:
    required = {"return_id", "order_id", "product_id", "return_qty", "refund_amount", "return_status"}
    if missing := (required - set(returns_df.columns)):
        raise ValueError(f"returns_df missing columns: {sorted(missing)}")

    df = returns_df.copy()
    df["return_id"] = pd.to_numeric(df["return_id"], errors="raise").astype("int64")
    df["order_id"] = pd.to_numeric(df["order_id"], errors="raise").astype("int64")
    df["product_id"] = pd.to_numeric(df["product_id"], errors="raise").astype("int64")
    df["return_qty"] = pd.to_numeric(df["return_qty"], errors="coerce")
    df["refund_amount"] = pd.to_numeric(df["refund_amount"], errors="coerce")
    df["return_status"] = df["return_status"].astype(str).str.strip().str.lower()

    valid = df[
        (df["return_status"].isin({"approved", "processed", "completed"}))
        & (df["return_qty"] > 0)
        & (df["refund_amount"] >= 0)
    ].copy()

    return valid.sort_values("return_id").reset_index(drop=True)