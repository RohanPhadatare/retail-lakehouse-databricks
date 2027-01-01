CREATE OR REFRESH MATERIALIZED VIEW retail_dev.gold.daily_sales
COMMENT 'Daily sales KPIs by subsidiary'
AS
SELECT
    subsidiary_id,
    order_date,
    count(distinct order_id) AS total_orders,
    sum(qty) AS total_units,
    sum(total_amount) AS total_revenue,
    round(
        sum(total_amount)/nullif(count(distinct order_id),0),
        2
    ) AS average_order_value
FROM retail_dev.silver.orders
GROUP BY
    subsidiary_id,
    order_date;


CREATE OR REFRESH MATERIALIZED VIEW retail_dev.gold.subsidiary_performance
COMMENT 'Sales performance by subsidiary'
AS
SELECT
    subsidiary_id,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(qty) AS total_units,
    SUM(total_amount) AS total_revenue,
    ROUND(
        SUM(total_amount) / NULLIF(COUNT(DISTINCT order_id), 0),
        2
    ) AS average_order_value
FROM retail_dev.silver.orders
GROUP BY subsidiary_id;


CREATE OR REFRESH MATERIALIZED VIEW retail_dev.gold.product_performance
COMMENT 'Product-level sales performance'
AS
SELECT
    subsidiary_id,
    sku,
    category,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(qty) AS units_sold,
    SUM(total_amount) AS total_revenue
FROM retail_dev.silver.orders
GROUP BY
    subsidiary_id,
    sku,
    category;


CREATE OR REFRESH MATERIALIZED VIEW retail_dev.gold.marketing_performance
COMMENT 'Campaign-level marketing performance'
AS
SELECT
    subsidiary_id,
    campaign_id,
    channel,
    COUNT(*) AS event_count,
    SUM(impressions) AS total_impressions,
    SUM(clicks) AS total_clicks,
    SUM(conversions) AS total_conversions,
    SUM(spend_usd) AS total_spend,
    ROUND(
        SUM(clicks) * 100.0 /
        NULLIF(SUM(impressions), 0),
        2
    ) AS ctr_pct,
    ROUND(
        SUM(conversions) * 100.0 /
        NULLIF(SUM(clicks), 0),
        2
    ) AS conversion_rate_pct
FROM retail_dev.silver.business_events_dedup
WHERE event_group = 'marketing'
GROUP BY
    subsidiary_id,
    campaign_id,
    channel;
