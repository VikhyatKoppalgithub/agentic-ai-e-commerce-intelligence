WITH customer_month AS (

    SELECT
        user_id,

        CAST(
            DATE_TRUNC('month', event_date)
            AS DATE
        ) AS purchase_month,

        COUNT(*) AS purchase_events,

        COALESCE(
            SUM(
                CASE
                    WHEN purchase_value_eligible = TRUE
                    THEN eligible_purchase_value
                    ELSE 0
                END
            ),
            0
        ) AS monetary_value

    FROM ecommerce_staging.ecommerce_events

    WHERE customer_analytics_eligible = TRUE
      AND purchase_analytics_eligible = TRUE
      AND event_type = 'purchase'
      AND user_id IS NOT NULL

    GROUP BY 1, 2

),

cohort_activity AS (

    SELECT
        user_id,
        purchase_month,
        purchase_events,
        monetary_value,

        MIN(purchase_month) OVER (
            PARTITION BY user_id
        ) AS cohort_month

    FROM customer_month

)

SELECT
    cohort_month,
    purchase_month,
    COUNT(*) AS active_customers,
    SUM(purchase_events) AS purchase_events,
    SUM(monetary_value) AS monetary_value

FROM cohort_activity

GROUP BY 1, 2

ORDER BY 1, 2;
