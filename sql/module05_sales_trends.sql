SELECT

    event_date,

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
            THEN recorded_purchase_value END
        ), 0
    ) AS recorded_purchase_value,

    COALESCE(
        SUM(
            CASE WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            THEN eligible_purchase_value END
        ), 0
    ) AS eligible_purchase_value

FROM ecommerce_staging.ecommerce_events

GROUP BY event_date

ORDER BY event_date;
