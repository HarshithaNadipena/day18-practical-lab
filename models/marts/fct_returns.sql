CREATE OR REPLACE TABLE fct_returns AS
WITH src AS (
    SELECT
        CAST(return_id AS BIGINT) AS return_id,
        CAST(order_id AS BIGINT) AS order_id,
        CAST(product_id AS BIGINT) AS product_id,
        CAST(return_qty AS INTEGER) AS return_qty,
        CAST(refund_amount AS NUMERIC(12, 2)) AS refund_amount,
        LOWER(TRIM(CAST(return_status AS VARCHAR))) AS return_status,
        CAST(returned_at AS TIMESTAMP) AS returned_at
    FROM read_csv('data/returns.csv', header = true, auto_detect = true)
)
SELECT
    return_id,
    order_id,
    product_id,
    return_qty,
    refund_amount,
    return_status,
    returned_at
FROM src
WHERE return_id IS NOT NULL
  AND order_id IS NOT NULL
  AND product_id IS NOT NULL
  AND return_qty > 0
  AND refund_amount >= 0
  AND return_status IN ('approved', 'processed', 'completed');