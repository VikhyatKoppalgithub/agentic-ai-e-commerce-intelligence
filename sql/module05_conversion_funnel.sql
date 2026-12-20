WITH session_events AS (

    SELECT

        user_id,

        customer_session_key,

        event_type,

        parsed_event_time,

        MIN(
            CASE WHEN event_type = 'view'
            THEN parsed_event_time END
        ) OVER (
            PARTITION BY user_id, customer_session_key
        ) AS first_view_time

    FROM ecommerce_staging.ecommerce_events

    WHERE session_funnel_eligible = TRUE

      AND user_id IS NOT NULL

      AND customer_session_key IS NOT NULL

      AND TRIM(customer_session_key) <> ''

      AND parsed_event_time IS NOT NULL

      AND event_type IN ('view', 'cart', 'purchase')
),

session_summary AS (

    SELECT

        user_id,

        customer_session_key,

        COUNT(*) AS session_event_count,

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

        MIN(first_view_time) AS first_view_time,

        MIN(
            CASE WHEN event_type = 'cart'
            THEN parsed_event_time END
        ) AS first_cart_time,

        MAX(
            CASE WHEN event_type = 'purchase'
            THEN parsed_event_time END
        ) AS last_purchase_time,

        MIN(
            CASE WHEN event_type = 'cart'
            AND parsed_event_time > first_view_time
            THEN parsed_event_time END
        ) AS first_cart_after_view

    FROM session_events

    GROUP BY

        user_id,

        customer_session_key
)

SELECT

    COUNT(*) AS total_sessions,

    SUM(session_event_count) AS analyzed_events,

    SUM(view_events) AS analyzed_view_events,

    SUM(cart_events) AS analyzed_cart_events,

    SUM(purchase_events) AS analyzed_purchase_events,

    SUM(
        CASE WHEN first_view_time IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS view_sessions,

    SUM(
        CASE WHEN first_cart_time IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS cart_sessions,

    SUM(
        CASE WHEN last_purchase_time IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS purchase_sessions,

    SUM(
        CASE WHEN first_cart_after_view IS NOT NULL
        THEN 1 ELSE 0 END
    ) AS ordered_view_cart_sessions,

    SUM(
        CASE WHEN first_cart_after_view IS NOT NULL
        AND last_purchase_time > first_cart_after_view
        THEN 1 ELSE 0 END
    ) AS ordered_view_cart_purchase_sessions,

    SUM(
        CASE WHEN last_purchase_time > first_view_time
        THEN 1 ELSE 0 END
    ) AS ordered_view_purchase_sessions,

    SUM(
        CASE WHEN last_purchase_time > first_cart_time
        THEN 1 ELSE 0 END
    ) AS ordered_cart_purchase_sessions,

    SUM(
        CASE WHEN first_cart_time IS NOT NULL
        AND last_purchase_time IS NULL
        THEN 1 ELSE 0 END
    ) AS cart_without_any_purchase_sessions,

    SUM(
        CASE WHEN first_cart_time IS NOT NULL
        AND last_purchase_time IS NOT NULL
        AND last_purchase_time <= first_cart_time
        THEN 1 ELSE 0 END
    ) AS cart_purchase_before_or_tied_sessions

FROM session_summary;
