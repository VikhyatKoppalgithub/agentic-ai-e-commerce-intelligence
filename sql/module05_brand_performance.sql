SELECT

    CASE

        WHEN brand_unresolved = TRUE

        OR brand IS NULL

        OR TRIM(brand) = ''

        THEN '[unresolved]'

        ELSE TRIM(brand)

    END AS brand_name,

    COUNT(*) AS total_events,

    COUNT(DISTINCT product_id) AS distinct_products,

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

    SUM(
        CASE WHEN brand_imputed = TRUE
        THEN 1 ELSE 0 END
    ) AS brand_imputed_events,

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

GROUP BY 1

ORDER BY 1;
