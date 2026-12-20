SELECT

    COUNT(*) AS total_events,

    MIN(event_date) AS first_event_date,

    MAX(event_date) AS last_event_date,

    SUM(
        CASE WHEN event_type = 'view'
        THEN 1 ELSE 0 END
    ) AS raw_view_events,

    SUM(
        CASE WHEN event_type = 'cart'
        THEN 1 ELSE 0 END
    ) AS raw_cart_events,

    SUM(
        CASE WHEN event_type = 'purchase'
        THEN 1 ELSE 0 END
    ) AS raw_purchase_events,

    SUM(
        CASE WHEN event_analytics_eligible = TRUE
        THEN 1 ELSE 0 END
    ) AS eligible_events,

    SUM(
        CASE WHEN event_type = 'view'
        AND event_analytics_eligible = TRUE
        THEN 1 ELSE 0 END
    ) AS eligible_view_events,

    SUM(
        CASE WHEN event_type = 'cart'
        AND event_analytics_eligible = TRUE
        THEN 1 ELSE 0 END
    ) AS eligible_cart_events,

    SUM(
        CASE WHEN event_type = 'purchase'
        AND event_analytics_eligible = TRUE
        THEN 1 ELSE 0 END
    ) AS eligible_purchase_events,

    COUNT(
        DISTINCT CASE
        WHEN customer_analytics_eligible = TRUE
        THEN user_id END
    ) AS eligible_unique_users,

    COUNT(
        DISTINCT CASE
        WHEN customer_analytics_eligible = TRUE
        AND purchase_analytics_eligible = TRUE
        AND event_type = 'purchase'
        THEN user_id END
    ) AS eligible_purchasing_users,

    SUM(
        CASE WHEN event_type = 'purchase'
        AND purchase_value_eligible = TRUE
        THEN 1 ELSE 0 END
    ) AS value_eligible_purchase_events,

    SUM(
        CASE WHEN event_type = 'purchase'
        AND purchase_value_eligible = TRUE
        AND eligible_purchase_value IS NULL
        THEN 1 ELSE 0 END
    ) AS eligible_value_null_count,

    SUM(
        CASE WHEN event_type = 'purchase'
        AND purchase_value_eligible = TRUE
        AND eligible_purchase_value < 0
        THEN 1 ELSE 0 END
    ) AS eligible_value_negative_count,

    COALESCE(
        SUM(
            CASE WHEN event_type = 'purchase'
            THEN recorded_purchase_value END
        ), 0
    ) AS recorded_purchase_value,

    COALESCE(
        SUM(
            CASE WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            THEN eligible_purchase_value END
        ), 0
    ) AS quality_eligible_purchase_value

FROM ecommerce_staging.ecommerce_events;
