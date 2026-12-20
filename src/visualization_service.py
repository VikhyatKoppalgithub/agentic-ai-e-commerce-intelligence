
# ======================================================================
# AGENTIC AI E-COMMERCE INTELLIGENCE
# VISUALIZATION SERVICE
# ======================================================================

import math

import altair as alt
import pandas as pd


# ======================================================================
# APPROVED VISUALIZATION QUERIES
# ======================================================================

APPROVED_VISUALIZATION_QUERIES = {
    "get_daily_sales",
    "get_price_performance",
    "get_rfm_segments",
    "get_customer_retention",
    "get_business_kpis",
}


# ======================================================================
# COLUMN RESOLUTION
# ======================================================================

def find_column(frame, candidates):

    columns = {
        str(column).strip().lower(): column
        for column in frame.columns
    }

    for candidate in candidates:

        if candidate.lower() in columns:
            return columns[candidate.lower()]

    return None


def readable_label(column):

    return str(column).replace("_", " ").capitalize()


def numeric_series(series):

    values = pd.to_numeric(
        series,
        errors="coerce",
    )

    return values.where(
        values.map(
            lambda value: (
                pd.notna(value)
                and math.isfinite(float(value))
            )
        )
    )


# ======================================================================
# CHART DATA PREPARATION
# ======================================================================

def prepare_chart_data(query_id, rows):

    if query_id not in APPROVED_VISUALIZATION_QUERIES:
        return None

    if not isinstance(rows, list) or not rows:
        return None

    if not all(isinstance(row, dict) for row in rows):
        return None

    frame = pd.DataFrame(rows)

    if frame.empty:
        return None

    # ------------------------------------------------------------------
    # DAILY SALES
    # ------------------------------------------------------------------

    if query_id == "get_daily_sales":

        date_column = find_column(
            frame,
            [
                "event_date",
                "sales_date",
                "purchase_date",
                "date",
            ],
        )

        metric_column = find_column(
            frame,
            [
                "purchase_events",
                "total_purchase_events",
                "daily_purchase_events",
                "eligible_purchase_value",
                "purchase_value",
                "total_purchase_value",
            ],
        )

        if date_column is None or metric_column is None:
            return None

        dates = pd.to_datetime(
            frame[date_column].astype("string"),
            errors="coerce",
        )

        chart_frame = pd.DataFrame(
            {
                "label": dates,
                "value": numeric_series(
                    frame[metric_column]
                ),
            }
        ).dropna()

        chart_frame = chart_frame.sort_values(
            "label"
        ).reset_index(drop=True)

        chart_type = (
            "line"
            if len(chart_frame) > 1
            else "date_bar"
        )

        title = (
            readable_label(metric_column)
            + " by date"
        )

        label_title = "Date"
        value_title = readable_label(metric_column)

    # ------------------------------------------------------------------
    # PRICE BAND PERFORMANCE
    # ------------------------------------------------------------------

    elif query_id == "get_price_performance":

        category_column = find_column(
            frame,
            [
                "price_band",
                "price_segment",
                "price_band_name",
                "price_category",
                "price_range",
                "band",
            ],
        )

        metric_column = find_column(
            frame,
            [
                "eligible_purchase_value",
                "total_eligible_purchase_value",
                "purchase_value",
                "total_purchase_value",
                "band_purchase_value",
                "revenue",
                "total_revenue",
                "purchase_events",
            ],
        )

        if category_column is None or metric_column is None:
            return None

        chart_frame = pd.DataFrame(
            {
                "label": frame[
                    category_column
                ].astype("string"),
                "value": numeric_series(
                    frame[metric_column]
                ),
            }
        ).dropna()

        chart_type = "bar"

        title = (
            readable_label(metric_column)
            + " by price band"
        )

        label_title = "Price band"
        value_title = readable_label(metric_column)

    # ------------------------------------------------------------------
    # RFM CUSTOMER SEGMENTATION
    # ------------------------------------------------------------------

    elif query_id == "get_rfm_segments":

        category_column = find_column(
            frame,
            [
                "rfm_segment",
                "customer_segment",
                "segment_name",
                "segment",
                "rfm_segment_name",
            ],
        )

        metric_column = find_column(
            frame,
            [
                "eligible_purchase_value",
                "total_eligible_purchase_value",
                "purchase_value",
                "total_purchase_value",
                "segment_purchase_value",
                "total_monetary_value",
                "monetary_value",
                "total_revenue",
                "revenue",
                "customer_count",
                "customers",
                "purchasing_users",
                "users",
            ],
        )

        if category_column is None or metric_column is None:
            return None

        chart_frame = pd.DataFrame(
            {
                "label": frame[
                    category_column
                ].astype("string"),
                "value": numeric_series(
                    frame[metric_column]
                ),
            }
        ).dropna()

        chart_type = "bar"

        title = (
            readable_label(metric_column)
            + " by RFM segment"
        )

        label_title = "Customer segment"
        value_title = readable_label(metric_column)

    # ------------------------------------------------------------------
    # CUSTOMER COHORT RETENTION
    # ------------------------------------------------------------------

    elif query_id == "get_customer_retention":

        cohort_column = find_column(
            frame,
            [
                "cohort_month",
                "first_purchase_month",
                "cohort",
                "cohort_date",
                "cohort_period",
            ],
        )

        period_column = find_column(
            frame,
            [
                "months_since_first_observed_purchase",
                "activity_month",
                "purchase_month",
                "retention_month",
                "month_number",
                "month_offset",
                "months_since_first_purchase",
                "period_number",
                "period",
            ],
        )

        metric_column = find_column(
            frame,
            [
                "retention_pct",
                "retention_rate_pct",
                "retention_percentage",
                "customer_retention_pct",
                "retention_rate",
                "retained_users",
                "retained_customers",
                "returning_buyers",
                "returning_users",
                "active_users",
            ],
        )

        observed_column = find_column(
            frame,
            [
                "is_observed",
                "observed",
                "observation_status",
                "period_observed",
            ],
        )

        if cohort_column is None or metric_column is None:
            return None

        # Preserve the distinction between zero retention
        # and retention that has not yet been observed.

        if observed_column is not None:

            observed = (
                frame[observed_column]
                .astype("string")
                .str.strip()
                .str.lower()
                .isin(
                    [
                        "true",
                        "t",
                        "1",
                        "1.0",
                        "yes",
                        "observed",
                    ]
                )
            )

            frame = frame.loc[observed].copy()

        labels = frame[
            cohort_column
        ].astype("string")

        if (
            period_column is not None
            and period_column != cohort_column
        ):

            labels = (
                labels
                + " / "
                + frame[period_column].astype("string")
            )

        chart_frame = pd.DataFrame(
            {
                "label": labels,
                "value": numeric_series(
                    frame[metric_column]
                ),
            }
        ).dropna()

        chart_type = "bar"

        title = "Observed cohort retention"

        label_title = "Cohort / observation period"
        value_title = readable_label(metric_column)

    # ------------------------------------------------------------------
    # EXECUTIVE BUSINESS KPIS
    # ------------------------------------------------------------------

    else:

        name_column = find_column(
            frame,
            [
                "metric_name",
                "metric",
                "kpi_name",
                "kpi",
            ],
        )

        value_column = find_column(
            frame,
            [
                "metric_value",
                "value",
                "kpi_value",
            ],
        )

        group_column = find_column(
            frame,
            [
                "analysis_area",
                "metric_group",
                "metric_category",
                "category",
                "kpi_group",
                "group",
            ],
        )

        if name_column is None or value_column is None:
            return None

        # Compare counts only.
        # Monetary values and percentages have different units.

        approved_metrics = {
            "total_events": "Total events",
            "eligible_unique_users": "Eligible unique users",
            "purchasing_users": "Purchasing users",
            "purchase_events": "Purchase events",
        }

        if group_column is not None:

            normalized_groups = (
                frame[group_column]
                .astype("string")
                .str.lower()
                .str.strip()
            )

            if normalized_groups.eq("executive").any():

                frame = frame.loc[
                    normalized_groups.eq("executive")
                ].copy()

        normalized = (
            frame[name_column]
            .astype("string")
            .str.lower()
            .str.strip()
        )

        count_mask = normalized.isin(
            approved_metrics
        )

        chart_frame = pd.DataFrame(
            {
                "label": normalized.loc[count_mask].map(
                    approved_metrics
                ),
                "value": numeric_series(
                    frame.loc[count_mask, value_column]
                ),
            }
        ).dropna()

        chart_type = "bar"

        title = "Executive business activity counts"
        label_title = "Business metric"
        value_title = "Count"

    # ------------------------------------------------------------------
    # FINAL DATA VALIDATION
    # ------------------------------------------------------------------

    if chart_frame.empty:
        return None

    if chart_frame["label"].duplicated().any():

        # Avoid silently summing or overlapping records
        # with ambiguous categories.

        return None

    chart_frame = chart_frame.reset_index(
        drop=True
    )

    if chart_type == "bar":

        chart_frame = chart_frame.sort_values(
            "value",
            ascending=False,
        ).reset_index(drop=True)

    return {
        "query_id": query_id,
        "title": title,
        "chart_type": chart_type,
        "label_title": label_title,
        "value_title": value_title,
        "data": chart_frame,
    }


# ======================================================================
# ALTAIR CHART CONSTRUCTION
# ======================================================================

def build_query_chart(query_id, rows):

    prepared = prepare_chart_data(
        query_id,
        rows,
    )

    if prepared is None:
        return None

    frame = prepared["data"]
    chart_type = prepared["chart_type"]

    base = alt.Chart(frame)

    if chart_type in ("line", "date_bar"):

        if chart_type == "line":

            base = base.mark_line(
                point=True,
                color="#2563EB",
                strokeWidth=2.5,
            )

        else:

            base = base.mark_bar(
                color="#2563EB",
                size=24,
            )

        chart = base.encode(
            x=alt.X(
                "label:T",
                title=prepared["label_title"],
                axis=alt.Axis(
                    format="%b %d",
                    labelOverlap=True,
                ),
            ),
            y=alt.Y(
                "value:Q",
                title=prepared["value_title"],
                scale=alt.Scale(
                    zero=True
                ),
            ),
            tooltip=[
                alt.Tooltip(
                    "label:T",
                    title="Date",
                    format="%Y-%m-%d",
                ),
                alt.Tooltip(
                    "value:Q",
                    title=prepared["value_title"],
                    format=",.2f",
                ),
            ],
        )

        if chart_type == "line":
            chart = chart.interactive()

    else:

        chart = base.mark_bar(
            color="#2563EB",
            cornerRadiusEnd=4,
        ).encode(
            x=alt.X(
                "value:Q",
                title=prepared["value_title"],
                scale=alt.Scale(
                    zero=True
                ),
            ),
            y=alt.Y(
                "label:N",
                title=prepared["label_title"],
                sort="-x",
            ),
            tooltip=[
                alt.Tooltip(
                    "label:N",
                    title=prepared["label_title"],
                ),
                alt.Tooltip(
                    "value:Q",
                    title=prepared["value_title"],
                    format=",.2f",
                ),
            ],
        )

    chart = chart.properties(
        title=prepared["title"],
        height=max(
            240,
            min(420, len(frame) * 38),
        ),
    )

    return chart


# ======================================================================
# STREAMLIT RENDERING
# ======================================================================

def render_query_charts(entry):

    import streamlit as st

    if not isinstance(entry, dict):
        return False

    if entry.get("status") != "OK":
        return False

    query_id = entry.get("query_id")
    rows = entry.get("rows", [])

    chart = build_query_chart(
        query_id,
        rows,
    )

    if chart is None:

        st.caption(
            "No compatible chart is available for these records. "
            "Review the source table below."
        )

        return False

    st.altair_chart(
        chart,
        width="stretch",
    )

    st.caption(
        f"Visualization: {query_id} · "
        "Chart generated from retrieved query evidence."
    )

    return True
