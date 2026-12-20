WITH product_metrics AS (

    SELECT

        product_id,

        COUNT(*) AS total_events,

        SUM(
            CASE WHEN event_type = 'view'
            THEN 1 ELSE 0 END
        ) AS view_events,

        SUM(
            CASE WHEN event_type = 'cart'
            THEN 1 ELSE 0 END
        ) AS cart_events,

        SUM(
            CASE WHEN event_type = 'purchase'
            THEN 1 ELSE 0 END
        ) AS purchase_events,

        SUM(
            CASE WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            THEN 1 ELSE 0 END
        ) AS value_eligible_purchase_events,

        COALESCE(
            SUM(
                CASE WHEN event_type = 'purchase'
                AND purchase_value_eligible = TRUE
                THEN eligible_purchase_value END
            ), 0
        ) AS purchase_value

    FROM ecommerce_staging.ecommerce_events

    WHERE product_id IS NOT NULL

    GROUP BY product_id
),

ranked AS (

    SELECT

        *,

        ROW_NUMBER() OVER (
            ORDER BY purchase_value DESC, product_id
        ) AS value_rank,

        ROW_NUMBER() OVER (
            ORDER BY purchase_events DESC, product_id
        ) AS purchase_rank,

        ROW_NUMBER() OVER (
            ORDER BY view_events DESC, product_id
        ) AS view_rank,

        ROW_NUMBER() OVER (

            ORDER BY

                CASE WHEN purchase_events = 0
                THEN 0 ELSE 1 END,

                view_events DESC,

                product_id

        ) AS no_purchase_view_rank,

        COUNT(*) OVER () AS total_products,

        SUM(
            CASE WHEN purchase_events > 0
            THEN 1 ELSE 0 END
        ) OVER () AS purchased_products,

        SUM(
            CASE WHEN view_events > 0
            THEN 1 ELSE 0 END
        ) OVER () AS viewed_products,

        SUM(
            CASE WHEN purchase_value > 0
            THEN 1 ELSE 0 END
        ) OVER () AS positive_value_products,

        SUM(
            CASE WHEN purchase_events = 0
            AND view_events > 0
            THEN 1 ELSE 0 END
        ) OVER () AS viewed_without_purchase_products,

        SUM(total_events) OVER () AS global_events,

        SUM(view_events) OVER () AS global_views,

        SUM(cart_events) OVER () AS global_carts,

        SUM(purchase_events) OVER () AS global_purchases,

        SUM(value_eligible_purchase_events) OVER ()
            AS global_value_eligible_purchases,

        SUM(purchase_value) OVER ()
            AS global_purchase_value

    FROM product_metrics
)

SELECT *

FROM ranked

WHERE

    (value_rank <= 100 AND purchase_value > 0)

    OR (purchase_rank <= 100 AND purchase_events > 0)

    OR (view_rank <= 100 AND view_events > 0)

    OR (
        no_purchase_view_rank <= 100
        AND purchase_events = 0
        AND view_events > 0
    )

ORDER BY value_rank;
