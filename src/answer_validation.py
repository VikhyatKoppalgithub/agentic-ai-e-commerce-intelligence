"""
Deterministic numerical answer validation for E-Commerce Intelligence.

Generates answers from retrieved analytics evidence for supported
business questions without database access or LLM inference.
"""

import re

from collections.abc import Mapping
from decimal import Decimal, InvalidOperation


VERIFIED_MODE = "DETERMINISTIC_EVIDENCE_ANSWER"
UNVERIFIED_MODE = "MODEL_INTERPRETATION_UNVERIFIED"

QUERY_TABLES = {
    "get_daily_sales": "daily_sales",
    "get_price_performance": "price_band_performance",
    "get_rfm_segments": "rfm_segments",
    "get_customer_retention": "customer_cohort_retention",
    "get_business_kpis": "business_kpis",
}

EXPECTED_ROWS = {
    "get_price_performance": 6,
    "get_rfm_segments": 7,
    "get_customer_retention": 4,
    "get_business_kpis": 21,
}


class EvidenceValidationError(ValueError):
    """Raised when evidence cannot support a verified answer."""


def normalize_question(question):
    if not isinstance(question, str):
        return ""

    question = question.lower().strip()
    question = re.sub(r"[.!?]+$", "", question)
    question = re.sub(r"\s+", " ", question)

    return question.strip()


def identify_intent(question):
    """
    Recognize narrowly scoped business questions.

    Unsupported questions remain model interpretations rather
    than being incorrectly assigned a deterministic answer.
    """

    q = normalize_question(question)

    executive_questions = {
        "summarize the key executive business kpis",
        "summarize the executive business kpis",
        "what are the key executive business kpis",
        "show me the key executive business kpis",
    }

    price_questions = {
        "which price band generated the highest eligible purchase value",
        "which price band generated the highest purchase value",
    }

    rfm_questions = {
        "which rfm customer segment generated the highest purchase value",
        "which rfm segment generated the highest purchase value",
    }

    retention_questions = {
        "how many october 2019 purchasing customers returned in november 2019",
        "how many october 2019 purchasing customers returned in november",
    }

    multi_tool_questions = {
        "analyze executive business kpis and customer retention together",
        "using the executive business kpis and customer retention, summarize business performance",
    }

    black_friday_questions = {
        "how many purchase events were recorded on november 29, 2019",
        "how many purchase events were recorded on november 29, 2019? report the exact count",
        "how many purchase events were recorded on november 29, 2019? return only the exact count",
        "how many purchase events were recorded on 2019-11-29",
    }

    mappings = [
        (executive_questions, "executive_kpis"),
        (price_questions, "price_band_performance"),
        (rfm_questions, "rfm_customer_segmentation"),
        (retention_questions, "customer_retention"),
        (multi_tool_questions, "multi_tool_analysis"),
        (black_friday_questions, "black_friday_purchases"),
    ]

    for questions, intent in mappings:
        if q in questions:
            return intent

    return None


def decimal_value(value):
    """Convert a numeric value without losing decimal precision."""

    if value is None or isinstance(value, bool):
        raise EvidenceValidationError("Missing or invalid numeric value.")

    try:
        number = Decimal(str(value).strip())
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise EvidenceValidationError(
            "Unable to interpret numeric evidence."
        ) from exc

    if not number.is_finite():
        raise EvidenceValidationError("Non-finite numeric evidence.")

    return number


def count_value(value):
    number = decimal_value(value)

    if number < 0 or number != number.to_integral_value():
        raise EvidenceValidationError(
            "Count must be a non-negative integer."
        )

    return int(number)


def money_value(value):
    number = decimal_value(value)

    if number < 0:
        raise EvidenceValidationError("Negative purchase value.")

    return number


def percentage_value(value):
    number = decimal_value(value)

    if not Decimal("0") <= number <= Decimal("100"):
        raise EvidenceValidationError("Invalid percentage.")

    return number


def format_count(value):
    return f"{count_value(value):,}"


def format_money(value):
    # Currency is intentionally unspecified.
    return f"{money_value(value):,.2f}"


def format_percentage(value):
    return f"{percentage_value(value):.2f}%"


def is_observed(value):
    if isinstance(value, bool):
        return value

    text = str(value).strip().lower()

    if text in {"true", "1", "t", "yes"}:
        return True

    if text in {"false", "0", "f", "no"}:
        return False

    raise EvidenceValidationError("Invalid observed flag.")


def extract_rows(result, query_id):
    """Require successful evidence from exactly one approved query."""

    if query_id not in QUERY_TABLES:
        raise EvidenceValidationError("Unapproved query.")

    audit = result.get("query_audit", [])

    if not isinstance(audit, list):
        raise EvidenceValidationError("Invalid query audit.")

    matches = [
        entry for entry in audit
        if isinstance(entry, Mapping)
        and entry.get("query_id") == query_id
    ]

    if len(matches) != 1:
        raise EvidenceValidationError(
            f"Expected exactly one evidence entry for {query_id}."
        )

    entry = matches[0]

    if str(entry.get("status", "")).upper() != "OK":
        raise EvidenceValidationError("Query was not successful.")

    source_table = entry.get("source_table")

    if source_table:
        allowed_tables = {
            QUERY_TABLES[query_id],
            f"ecommerce_analytics.{QUERY_TABLES[query_id]}",
        }

        if source_table not in allowed_tables:
            raise EvidenceValidationError("Unexpected source table.")

    rows = entry.get("rows")

    if not isinstance(rows, list) or not rows:
        raise EvidenceValidationError("No usable query evidence.")

    if not all(isinstance(row, Mapping) for row in rows):
        raise EvidenceValidationError("Invalid evidence row.")

    expected = EXPECTED_ROWS.get(query_id)

    if expected is not None and len(rows) != expected:
        raise EvidenceValidationError(
            f"Incomplete evidence for {query_id}."
        )

    returned_count = entry.get("returned_row_count")

    if returned_count is not None:
        if count_value(returned_count) != len(rows):
            raise EvidenceValidationError(
                "Evidence row count mismatch."
            )

    return rows


def kpi_index(rows):
    """Index KPIs by analysis area and metric, not metric alone."""

    indexed = {}

    for row in rows:
        area = str(row["analysis_area"]).strip().lower()
        metric = str(row["metric"]).strip().lower()

        key = (area, metric)

        if key in indexed:
            raise EvidenceValidationError("Duplicate KPI record.")

        indexed[key] = decimal_value(row["metric_value"])

    return indexed


def required_kpi(indexed, area, metric):
    key = (area, metric)

    if key not in indexed:
        raise EvidenceValidationError(
            f"Missing KPI: {area}/{metric}"
        )

    return indexed[key]


def executive_answer(rows):
    indexed = kpi_index(rows)

    definitions = [
        (
            "Total e-commerce events",
            "executive",
            "total_events",
            format_count,
        ),
        (
            "Purchase events",
            "executive",
            "purchase_events",
            format_count,
        ),
        (
            "Eligible unique users",
            "executive",
            "eligible_unique_users",
            format_count,
        ),
        (
            "Purchasing users",
            "executive",
            "purchasing_users",
            format_count,
        ),
        (
            "Eligible purchase value",
            "executive",
            "eligible_purchase_value",
            format_money,
        ),
        (
            "October purchase value",
            "sales",
            "october_purchase_value",
            format_money,
        ),
        (
            "November purchase value",
            "sales",
            "november_purchase_value",
            format_money,
        ),
        (
            "Premium purchase value",
            "pricing",
            "premium_purchase_value",
            format_money,
        ),
        (
            "Premium purchase value share",
            "pricing",
            "premium_value_share_pct",
            format_percentage,
        ),
    ]

    lines = ["**Verified executive business KPIs**", ""]

    for label, area, metric, formatter in definitions:
        value = required_kpi(indexed, area, metric)
        lines.append(f"- **{label}:** {formatter(value)}")

    lines.extend([
        "",
        "Purchase values are reported in the dataset's original "
        "units. Currency has not been independently established.",
    ])

    return "\n".join(lines)


def ranking_answer(rows, category_column, value_column, label):
    """
    Determine the maximum from actual evidence.
    Preserve ties rather than arbitrarily selecting one category.
    """

    values = {}

    for row in rows:
        raw_category = row[category_column]

        if raw_category is None:
            raise EvidenceValidationError("Missing category.")

        category = str(raw_category).strip()

        if not category:
            raise EvidenceValidationError("Empty category.")

        if category in values:
            raise EvidenceValidationError("Duplicate category.")

        values[category] = money_value(row[value_column])

    if not values:
        raise EvidenceValidationError("No ranking evidence.")

    highest = max(values.values())

    winners = sorted(
        category
        for category, value in values.items()
        if value == highest
    )

    names = ", ".join(winners)

    return (
        f"Highest-performing {label}: **{names}**.\n\n"
        f"Purchase value: **{format_money(highest)}**.\n\n"
        "Value is reported in the dataset's original units."
    )


def retention_answer(rows):
    records = {}

    for row in rows:
        cohort = str(row["cohort_month"]).strip()[:7]

        period = count_value(
            row["months_since_first_observed_purchase"]
        )

        key = (cohort, period)

        if key in records:
            raise EvidenceValidationError(
                "Duplicate cohort-period record."
            )

        records[key] = row

    target = records.get(("2019-10", 1))

    if target is None:
        raise EvidenceValidationError(
            "October-to-November retention evidence is missing."
        )

    if not is_observed(target["observed"]):
        raise EvidenceValidationError(
            "Requested retention period was not observed."
        )

    cohort_size = count_value(target["cohort_size"])
    active = count_value(target["active_customers"])
    rate = percentage_value(target["retention_pct"])

    if cohort_size == 0 or active > cohort_size:
        raise EvidenceValidationError(
            "Inconsistent retention counts."
        )

    calculated_rate = (
        Decimal(active) / Decimal(cohort_size) * Decimal(100)
    )

    if abs(calculated_rate - rate) > Decimal("0.015"):
        raise EvidenceValidationError(
            "Retention percentage does not reconcile."
        )

    return (
        f"**{active:,}** October 2019 purchasing customers "
        "returned in November 2019.\n\n"
        f"- October cohort size: {cohort_size:,}\n"
        f"- Returning customers: {active:,}\n"
        f"- Retention rate: {rate:.2f}%"
    )


def black_friday_answer(rows):
    matches = [
        row for row in rows
        if str(row["event_date"])[:10] == "2019-11-29"
    ]

    if len(matches) != 1:
        raise EvidenceValidationError(
            "Expected exactly one Black Friday record."
        )

    return format_count(matches[0]["purchase_events"])


def generate_verified_answer(intent, result):
    if intent == "executive_kpis":
        return executive_answer(
            extract_rows(result, "get_business_kpis")
        )

    if intent == "black_friday_purchases":
        return black_friday_answer(
            extract_rows(result, "get_daily_sales")
        )

    if intent == "price_band_performance":
        return ranking_answer(
            extract_rows(result, "get_price_performance"),
            "price_band",
            "eligible_purchase_value",
            "price band",
        )

    if intent == "rfm_customer_segmentation":
        return ranking_answer(
            extract_rows(result, "get_rfm_segments"),
            "rfm_segment",
            "monetary_value",
            "RFM customer segment",
        )

    if intent == "customer_retention":
        return retention_answer(
            extract_rows(result, "get_customer_retention")
        )

    if intent == "multi_tool_analysis":
        executive = executive_answer(
            extract_rows(result, "get_business_kpis")
        )

        retention = retention_answer(
            extract_rows(result, "get_customer_retention")
        )

        return (
            executive
            + "\n\n**Customer retention**\n\n"
            + retention
        )

    raise EvidenceValidationError("Unsupported deterministic intent.")


def validate_analytics_answer(question, result):
    """
    Preserve query evidence and execution metadata.

    Generate deterministic answers for recognized questions.

    Do not claim arbitrary model-generated answers are verified.
    """

    if not isinstance(result, Mapping):
        raise TypeError("Result must be a mapping.")

    output = dict(result)

    intent = identify_intent(question)

    output["answer_validation"] = {
        "intent": intent,
        "status": "NOT_EVALUATED",
        "currency_verified": False,
        "additional_queries": 0,
        "additional_llm_requests": 0,
    }

    if str(result.get("status", "")).upper() != "OK":
        output["answer_validation"]["status"] = (
            "UPSTREAM_REQUEST_FAILED"
        )
        return output

    if result.get("request_closed") is not True:
        output["status"] = "ERROR"
        output["answer"] = (
            "The analytics request did not close correctly. "
            "A verified answer cannot be provided."
        )
        output["answer_mode"] = "EVIDENCE_VALIDATION_FAILED"
        output["error"] = output["answer"]
        output["answer_validation"]["status"] = "REQUEST_NOT_CLOSED"

        return output

    if intent is None:
        output["answer_validation"]["status"] = (
            "MODEL_INTERPRETATION_UNVERIFIED"
        )

        # Preserve the earlier exact-date verification mechanism.
        if result.get("answer_mode") not in {
            "MODEL_EXACT_VALUE_VERIFIED",
            "VERIFIED_DATA_FALLBACK",
        }:
            output["answer_mode"] = UNVERIFIED_MODE

        return output

    try:
        answer = generate_verified_answer(intent, result)

    except (
        EvidenceValidationError,
        KeyError,
        TypeError,
        ValueError,
        ArithmeticError,
    ) as exc:

        output["status"] = "ERROR"
        output["answer"] = (
            "The retrieved evidence is insufficient or inconsistent. "
            "A verified numerical answer cannot be provided."
        )
        output["error"] = output["answer"]
        output["answer_mode"] = "EVIDENCE_VALIDATION_FAILED"

        output["answer_validation"].update({
            "status": "FAILED",
            "reason": str(exc),
        })

        return output

    output["answer"] = answer
    output["answer_mode"] = VERIFIED_MODE

    output["answer_validation"].update({
        "status": "VERIFIED_DETERMINISTIC",
        "model_answer_replaced": (
            answer != result.get("answer")
        ),
        "evidence_based": True,
    })

    return output
