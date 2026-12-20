
"""Request-scoped Strands analytics tools."""

import json
import re
import time

from datetime import datetime
from decimal import Decimal
from threading import RLock

from strands import tool

from .redshift_service import (
    APPROVED_TABLES,
    EXPECTED_ROWS
)


def extract_requested_date(question):

    pattern = (
        r"^\s*how many purchase events were recorded on\s+"
        r"("
        r"\d{4}-\d{2}-\d{2}"
        r"|"
        r"[A-Za-z]+\s+\d{1,2},\s+\d{4}"
        r")"
        r"\s*\?"
        r"(?:\s*(?:report|return|give)\s+"
        r"(?:only\s+)?the exact count\.?)?"
        r"\s*$"
    )

    match = re.fullmatch(
        pattern,
        question,
        flags=re.IGNORECASE
    )

    if not match:

        return None

    date_text = match.group(1)

    if re.fullmatch(
        r"\d{4}-\d{2}-\d{2}",
        date_text
    ):

        return datetime.strptime(
            date_text,
            "%Y-%m-%d"
        ).date().isoformat()

    return datetime.strptime(
        date_text,
        "%B %d, %Y"
    ).date().isoformat()


def optimize_daily_result(result, requested_date):

    if not requested_date:

        return dict(result)

    if result.get("status") != "OK":

        return dict(result)

    rows = result.get("rows")

    if not isinstance(rows, list):

        raise RuntimeError(
            "Invalid analytics result format."
        )

    matching_rows = [
        row
        for row in rows
        if str(
            row.get("event_date", "")
        )[:10] == requested_date
    ]

    if not matching_rows:

        return {
            "status": "NO_DATA",
            "query_id": "get_daily_sales",
            "source_table": result[
                "source_table"
            ],
            "requested_date": requested_date,
            "row_count": 0,
            "rows": [],
            "message": (
                "The requested date is not present "
                "in the available dataset."
            )
        }

    if len(matching_rows) != 1:

        raise RuntimeError(
            "Expected one daily analytics record."
        )

    record = matching_rows[0]

    value = Decimal(
        str(record["purchase_events"])
    )

    if (
        not value.is_finite()
        or value < 0
        or value != value.to_integral_value()
    ):

        raise RuntimeError(
            "Invalid purchase event count."
        )

    return {
        **result,
        "original_row_count": len(rows),
        "row_count": 1,
        "requested_date": requested_date,
        "context_optimized": True,
        "rows": [
            {
                "event_date": requested_date,
                "purchase_events": int(value)
            }
        ]
    }


class AnalyticsRequest:

    def __init__(
        self,
        redshift_service,
        question,
        max_queries=3
    ):

        if not isinstance(question, str):

            raise TypeError(
                "Question must be a string."
            )

        if not question.strip():

            raise ValueError(
                "Question cannot be empty."
            )

        if type(max_queries) is not int:

            raise TypeError(
                "Query limit must be an integer."
            )

        if not 1 <= max_queries <= 5:

            raise ValueError(
                "Query limit must be between 1 and 5."
            )

        self.service = redshift_service

        self.question = question.strip()

        self.requested_date = extract_requested_date(
            self.question
        )

        self.max_queries = max_queries
        self.remaining_queries = max_queries

        self.active = False
        self.closed = False

        self.audit = []

        self.lock = RLock()

        self.tools = self._build_tools()

        self.registry = {
            registered_tool.tool_spec["name"]:
                registered_tool
            for registered_tool in self.tools
        }

    # ==================================================================
    # REQUEST LIFECYCLE
    # ==================================================================

    def __enter__(self):

        with self.lock:

            if self.active or self.closed:

                raise RuntimeError(
                    "Analytics request cannot be reused."
                )

            self.active = True

            return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        with self.lock:

            self.active = False
            self.closed = True
            self.remaining_queries = 0

        return False

    # ==================================================================
    # SAFE TOOL RESPONSE
    # ==================================================================

    @staticmethod
    def serialize(payload):

        return json.dumps(
            payload,
            default=str,
            ensure_ascii=False,
            allow_nan=False
        )

    @classmethod
    def blocked(cls, message):

        return cls.serialize({
            "status": "BLOCKED",
            "message": message,
            "row_count": 0,
            "rows": []
        })

    # ==================================================================
    # CONTROLLED ANALYTICS DISPATCH
    # ==================================================================

    def dispatch(self, query_id):

        with self.lock:

            if not self.active or self.closed:

                return self.blocked(
                    "Live analytics request is not active."
                )

            if (
                type(query_id) is not str
                or query_id not in APPROVED_TABLES
            ):

                return self.blocked(
                    "Unsupported analytics query."
                )

            if self.remaining_queries <= 0:

                return self.blocked(
                    "Analytics query allowance exhausted."
                )

            self.remaining_queries -= 1

            started = time.perf_counter()

            audit_entry = {
                "query_id": query_id,
                "source_table": APPROVED_TABLES[
                    query_id
                ],
                "status": "SUBMITTED"
            }

            self.audit.append(audit_entry)

            try:

                result = self.service.execute(
                    query_id
                )

                if result.get("status") != "OK":

                    raise RuntimeError(
                        "Analytics service did not return OK."
                    )

                if result.get("query_id") != query_id:

                    raise RuntimeError(
                        "Unexpected query identity."
                    )

                if (
                    result.get("source_table")
                    != APPROVED_TABLES[query_id]
                ):

                    raise RuntimeError(
                        "Unexpected query source table."
                    )

                rows = result.get("rows")

                if not isinstance(rows, list):

                    raise RuntimeError(
                        "Invalid analytics rows."
                    )

                if (
                    len(rows) != EXPECTED_ROWS[query_id]
                    or result.get("row_count") != len(rows)
                ):

                    raise RuntimeError(
                        "Analytics result count mismatch."
                    )

                # Only pass the information needed
                # by the LLM.

                payload = {
                    "status": "OK",
                    "query_id": query_id,
                    "source_table": (
                        APPROVED_TABLES[query_id]
                    ),
                    "row_count": len(rows),
                    "rows": rows
                }

                original_bytes = len(
                    self.serialize(payload)
                    .encode("utf-8")
                )

                if query_id == "get_daily_sales":

                    payload = optimize_daily_result(
                        payload,
                        self.requested_date
                    )

                serialized = self.serialize(
                    payload
                )

                optimized_bytes = len(
                    serialized.encode("utf-8")
                )

                reduction = (
                    1 - optimized_bytes
                    / original_bytes
                ) * 100

                audit_entry.update({
                    "status": payload["status"],
                    "statement_id": result.get(
                        "statement_id"
                    ),
                    "original_row_count": len(rows),
                    "returned_row_count": (
                        payload["row_count"]
                    ),
                    "rows": payload["rows"],
                    "context_optimized": bool(
                        payload.get(
                            "context_optimized",
                            False
                        )
                    ),
                    "original_bytes": original_bytes,
                    "optimized_bytes": optimized_bytes,
                    "context_reduction_pct": round(
                        reduction,
                        2
                    ),
                    "elapsed_seconds": round(
                        time.perf_counter() - started,
                        2
                    )
                })

                return serialized

            except Exception as exc:

                audit_entry.update({
                    "status": "ERROR",
                    "error_type": type(exc).__name__,
                    "elapsed_seconds": round(
                        time.perf_counter() - started,
                        2
                    )
                })

                # Internal AWS errors and credentials
                # are not passed to the language model.

                return self.serialize({
                    "status": "ERROR",
                    "query_id": query_id,
                    "message": (
                        "The analytics request failed. "
                        "No verified result is available."
                    ),
                    "row_count": 0,
                    "rows": []
                })

    # ==================================================================
    # STRANDS TOOL REGISTRATION
    # ==================================================================

    def _build_tools(self):

        dispatch = self.dispatch

        @tool
        def get_business_kpis() -> str:
            """
            Retrieve executive e-commerce business KPIs,
            including total events, purchasing users,
            purchase value and conversion metrics.
            """

            return dispatch(
                "get_business_kpis"
            )

        @tool
        def get_daily_sales() -> str:
            """
            Retrieve daily sales and purchase events.

            For supported single-date purchase-count
            questions, return the relevant record only.
            """

            return dispatch(
                "get_daily_sales"
            )

        @tool
        def get_price_performance() -> str:
            """
            Retrieve price band performance,
            premium purchasing and purchase value.
            """

            return dispatch(
                "get_price_performance"
            )

        @tool
        def get_rfm_segments() -> str:
            """
            Retrieve customer recency, frequency,
            monetary value and RFM segmentation.
            """

            return dispatch(
                "get_rfm_segments"
            )

        @tool
        def get_customer_retention() -> str:
            """
            Retrieve customer cohort retention,
            returning buyers and purchasing populations.
            """

            return dispatch(
                "get_customer_retention"
            )

        return [
            get_business_kpis,
            get_daily_sales,
            get_price_performance,
            get_rfm_segments,
            get_customer_retention
        ]

    # ==================================================================
    # SAFE AUDIT SUMMARY
    # ==================================================================

    def metrics(self):

        with self.lock:

            return {
                "active": self.active,
                "closed": self.closed,
                "maximum_queries": self.max_queries,
                "remaining_queries": (
                    self.remaining_queries
                ),
                "executed_tool_requests": len(self.audit),
                "successful_tool_requests": sum(
                    entry["status"] == "OK"
                    for entry in self.audit
                )
            }
