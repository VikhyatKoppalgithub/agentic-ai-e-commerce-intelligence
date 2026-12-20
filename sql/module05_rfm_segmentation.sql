WITH customer_rfm AS (

    SELECT

        user_id,

        DATEDIFF(
            day,
            MAX(event_date),
            DATE '2019-12-01'
        ) AS recency_days,

        COUNT(DISTINCT event_date) AS frequency_days,

        COUNT(*) AS purchase_events,

        COALESCE(
            SUM(
                CASE WHEN purchase_value_eligible = TRUE
                THEN eligible_purchase_value END
            ), 0
        ) AS monetary_value

    FROM ecommerce_staging.ecommerce_events

    WHERE customer_analytics_eligible = TRUE

      AND purchase_analytics_eligible = TRUE

      AND event_type = 'purchase'

      AND user_id IS NOT NULL

    GROUP BY user_id
),

scored AS (

    SELECT

        *,

        CASE

            WHEN recency_days <= 7 THEN 5

            WHEN recency_days <= 14 THEN 4

            WHEN recency_days <= 30 THEN 3

            WHEN recency_days <= 45 THEN 2

            ELSE 1

        END AS r_score,

        CASE

            WHEN frequency_days >= 5 THEN 5

            WHEN frequency_days = 4 THEN 4

            WHEN frequency_days = 3 THEN 3

            WHEN frequency_days = 2 THEN 2

            ELSE 1

        END AS f_score,

        CASE

            WHEN monetary_value >= 1500 THEN 5

            WHEN monetary_value >= 750 THEN 4

            WHEN monetary_value >= 300 THEN 3

            WHEN monetary_value >= 100 THEN 2

            ELSE 1

        END AS m_score

    FROM customer_rfm
),

segmented AS (

    SELECT

        *,

        CASE

            WHEN r_score >= 4
            AND f_score >= 4
            AND m_score >= 4

                THEN 'Champions'

            WHEN r_score = 1
            AND f_score = 1

                THEN 'Potentially inactive'

            WHEN r_score <= 2
            AND f_score >= 2

                THEN 'At-risk repeat purchasers'

            WHEN r_score >= 3
            AND f_score >= 3

                THEN 'Loyal purchasers'

            WHEN m_score >= 4

                THEN 'High-value purchasers'

            WHEN r_score >= 4
            AND f_score = 1

                THEN 'Recent single-day purchasers'

            ELSE 'Other purchasers'

        END AS rfm_segment

    FROM scored
)

SELECT

    rfm_segment,

    COUNT(*) AS customers,

    SUM(recency_days) AS total_recency_days,

    SUM(frequency_days) AS total_purchase_days,

    SUM(purchase_events) AS purchase_events,

    SUM(monetary_value) AS monetary_value,

    SUM(
        CASE WHEN frequency_days >= 2
        THEN 1 ELSE 0 END
    ) AS multi_day_customers,

    SUM(r_score) AS total_r_score,

    SUM(f_score) AS total_f_score,

    SUM(m_score) AS total_m_score,

    MIN(recency_days) AS min_recency,

    MAX(recency_days) AS max_recency,

    SUM(
        CASE WHEN recency_days NOT BETWEEN 1 AND 61

        OR frequency_days NOT BETWEEN 1 AND 61

        OR purchase_events < frequency_days

        OR monetary_value < 0

        OR r_score NOT BETWEEN 1 AND 5

        OR f_score NOT BETWEEN 1 AND 5

        OR m_score NOT BETWEEN 1 AND 5

        THEN 1 ELSE 0 END
    ) AS invalid_customers

FROM segmented

GROUP BY rfm_segment

ORDER BY rfm_segment;
