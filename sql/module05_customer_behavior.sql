WITH customer_activity AS (

    SELECT

        user_id,

        COUNT(*) AS customer_events,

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
            AND purchase_analytics_eligible = TRUE
            THEN 1 ELSE 0 END
        ) AS purchase_events,

        COUNT(
            DISTINCT CASE
            WHEN event_type = 'purchase'
            AND purchase_analytics_eligible = TRUE
            THEN event_date END
        ) AS purchase_days,

        COALESCE(
            SUM(
                CASE WHEN event_type = 'purchase'
                AND purchase_analytics_eligible = TRUE
                AND purchase_value_eligible = TRUE
                THEN eligible_purchase_value END
            ), 0
        ) AS purchase_value

    FROM ecommerce_staging.ecommerce_events

    WHERE customer_analytics_eligible = TRUE
      AND user_id IS NOT NULL

    GROUP BY user_id
),

customer_segments AS (

    SELECT

        *,

        CASE

            WHEN purchase_events = 0
            THEN 'Non-purchasing users'

            WHEN purchase_events = 1
            THEN 'Single purchase event'

            WHEN purchase_days = 1
            THEN 'Multiple events on one day'

            ELSE 'Purchases on multiple days'

        END AS customer_segment

    FROM customer_activity
)

SELECT

    customer_segment,

    COUNT(*) AS user_count,

    SUM(customer_events) AS customer_events,

    SUM(view_events) AS view_events,

    SUM(cart_events) AS cart_events,

    SUM(purchase_events) AS purchase_events,

    SUM(purchase_days) AS customer_purchase_days,

    SUM(purchase_value) AS eligible_purchase_value,

    SUM(
        CASE WHEN purchase_days > purchase_events

        OR (
            purchase_events > 0
            AND purchase_days = 0
        )

        THEN 1 ELSE 0 END

    ) AS invalid_customer_count

FROM customer_segments

GROUP BY customer_segment

ORDER BY customer_segment;
