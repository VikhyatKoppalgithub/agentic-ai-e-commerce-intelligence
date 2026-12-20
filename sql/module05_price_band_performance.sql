SELECT

    COALESCE(
        NULLIF(TRIM(price_band), ''),
        '[unclassified]'
    ) AS price_band,

    MIN(price_band_order) AS band_order,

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
        CASE
            WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            THEN 1 ELSE 0
        END
    ) AS value_eligible_purchase_events,

    COALESCE(
        SUM(recorded_purchase_value),
        0
    ) AS recorded_purchase_value,

    COALESCE(
        SUM(
            CASE
                WHEN purchase_value_eligible = TRUE
                THEN eligible_purchase_value
                ELSE 0
            END
        ),
        0
    ) AS eligible_purchase_value,

    SUM(
        CASE
            WHEN event_type = 'purchase'
            AND purchase_value_eligible = TRUE
            AND is_premium_price = TRUE
            THEN 1 ELSE 0
        END
    ) AS premium_purchase_events,

    COALESCE(
        SUM(
            CASE
                WHEN event_type = 'purchase'
                AND purchase_value_eligible = TRUE
                AND is_premium_price = TRUE
                THEN eligible_purchase_value
                ELSE 0
            END
        ),
        0
    ) AS premium_purchase_value

FROM ecommerce_staging.ecommerce_events

GROUP BY 1

ORDER BY band_order, price_band;
