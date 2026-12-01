import pandas as pd
import pytest
from transforms.clean_orders import dedupe_and_join_orders
from transforms.clean_returns import clean_returns


def test_dedupe_and_join_prevents_row_inflation():
    orders = pd.DataFrame(
        {
            "order_id": [10, 10, 20],
            "customer_id": [1, 1, 2],
            "order_date": ["2026-01-01", "2026-01-01", "2026-01-02"],
            "total_amount": [100.0, 100.0, 50.0],
            "status": ["completed", "completed", "completed"],
        }
    )
    items = pd.DataFrame(
        {
            "order_item_id": [101, 101, 102],
            "order_id": [10, 10, 20],
            "product_id": [5, 5, 8],
            "quantity": [1, 1, 2],
            "line_total": [100.0, 100.0, 50.0],
        }
    )

    out = dedupe_and_join_orders(orders, items)
    assert len(out) == 2
    assert list(out["order_id"]) == [10, 20]


def test_clean_returns_filters_invalid_and_rejected():
    raw = pd.DataFrame(
        {
            "return_id": [1, 2, 3, 4],
            "order_id": [10, 11, 12, 13],
            "product_id": [5, 6, 7, 8],
            "return_qty": [1, 0, 2, 1],
            "refund_amount": [25.0, 10.0, -5.0, 30.0],
            "return_status": ["APPROVED", "approved", "completed", "rejected"],
        }
    )

    cleaned = clean_returns(raw)
    assert list(cleaned["return_id"]) == [1]
    assert list(cleaned["refund_amount"]) == [25.0]


def test_missing_columns_raises():
    with pytest.raises(ValueError):
        clean_returns(pd.DataFrame({"return_id": [1]}))