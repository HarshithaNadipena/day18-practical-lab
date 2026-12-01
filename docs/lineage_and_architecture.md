## Pipeline Lineage & Architecture Update

### Upstream -> Transform -> Downstream Lineage
1. **Sources:**
   - `orders` (`order_id`, `customer_id`, `order_date`, `total_amount`, `status`)
   - `order_items` (`order_item_id`, `order_id`, `product_id`, `quantity`, `line_total`)
   - `returns` (`return_id`, `order_id`, `product_id`, `return_qty`, `refund_amount`, `return_status`, `returned_at`) — added from `specs/returns_source.yml`
2. **Transforms & Fixes:**
   - `transforms/clean_orders.py`: Deduplicates `orders` and `order_items` keys prior to joining so duplicate keys do not multiply rows.
   - `transforms/clean_returns.py`: Normalizes `return_status` and filters out non-positive quantities, negative refund amounts, and non-approved/non-completed returns.
   - `models/marts/fct_returns.sql`: Casts and filters `returns` data into a clean fact model (`fct_returns`).
3. **Storage & Performance:**
   - Added composite/covering indexes on `orders` and `returns` for filtered aggregations and joins.
   - Created range-partitioned `orders_partitioned` by `order_date` and physically clustered partitions (`CLUSTER`) along `order_date`.