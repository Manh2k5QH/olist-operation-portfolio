-- Observed commercial values only. Purchase-date attribution is not a cash-flow
-- calendar or recognition policy. H1 uses January-June in each year, avoiding
-- the sparse September/October 2018 extract tail. Amounts are BRL.

-- Q1: Like-calendar-period actuals, with each child source aggregated per order.
WITH item_totals AS (
    SELECT order_id, SUM(price::DECIMAL(18,2)) AS gmv,
           SUM(freight_value::DECIMAL(18,2)) AS freight
    FROM read_csv_auto('data/olist_order_items_dataset.csv', header=true)
    GROUP BY order_id
), payment_totals AS (
    SELECT order_id, SUM(payment_value::DECIMAL(18,2)) AS recorded_payments
    FROM read_csv_auto('data/olist_order_payments_dataset.csv', header=true)
    GROUP BY order_id
)
SELECT YEAR(o.purchased_at) AS purchase_year,
       COUNT(*) AS created_orders,
       COUNT(i.order_id) AS item_orders,
       SUM(i.gmv) AS item_gmv,
       SUM(i.freight) AS customer_freight,
       SUM(p.recorded_payments) AS recorded_payments,
       SUM(i.gmv) / NULLIF(COUNT(i.order_id),0) AS item_order_aov,
       SUM(i.freight) / NULLIF(SUM(i.gmv)+SUM(i.freight),0) AS customer_freight_share
FROM stg_orders o
LEFT JOIN item_totals i USING(order_id)
LEFT JOIN payment_totals p USING(order_id)
WHERE (o.purchased_at >= DATE '2017-01-01' AND o.purchased_at < DATE '2017-07-01')
   OR (o.purchased_at >= DATE '2018-01-01' AND o.purchased_at < DATE '2018-07-01')
GROUP BY purchase_year ORDER BY purchase_year;

-- Q2: Source order status for payment-bearing orders with no item rows.
-- Status is an observation, not evidence of refund, fee or settlement timing.
WITH item_ids AS (
    SELECT DISTINCT order_id
    FROM read_csv_auto('data/olist_order_items_dataset.csv', header=true)
), payment_totals AS (
    SELECT order_id, SUM(payment_value::DECIMAL(18,2)) AS recorded_payments
    FROM read_csv_auto('data/olist_order_payments_dataset.csv', header=true)
    GROUP BY order_id
)
SELECT o.order_status, COUNT(*) AS orders_without_items,
       SUM(p.recorded_payments) AS recorded_payments
FROM stg_orders o
JOIN payment_totals p USING(order_id)
LEFT JOIN item_ids i USING(order_id)
WHERE i.order_id IS NULL
GROUP BY o.order_status ORDER BY recorded_payments DESC;
