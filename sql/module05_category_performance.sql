SELECT

    COALESCE(
        NULLIF(TRIM(category_main), ''),
        '[missing]'
    ) AS main_category,

    COALESCE(
        NULLIF(TRIM(category_subcategory), ''),
        '[missing]'
    ) AS subcategory,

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
    ) AS purchase_value,

    COALESCE(
        SUM(
            CASE WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            AND event_date >= DATE '2019-10-01'
            AND event_date < DATE '2019-11-01'
            THEN eligible_purchase_value END
        ), 0
    ) AS october_value,

    COALESCE(
        SUM(
            CASE WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            AND event_date >= DATE '2019-11-01'
            AND event_date < DATE '2019-12-01'
            THEN eligible_purchase_value END
        ), 0
    ) AS november_value

FROM ecommerce_staging.ecommerce_events

GROUP BY 1, 2

ORDER BY 1, 2;
