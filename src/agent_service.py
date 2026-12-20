
"""Standalone local agent for e-commerce intelligence."""

import json
import re
import time

from pathlib import Path
from threading import RLock
from decimal import Decimal, InvalidOperation

from strands import Agent
from strands.models.ollama import OllamaModel

from .redshift_service import RedshiftService
from .analytics_tools import AnalyticsRequest


def numeric_equals(value, expected):

    if value is None or isinstance(value, bool):

        return False

    try:

        actual = Decimal(
            str(value).replace(",", "").strip()
        )

        target = Decimal(
            str(expected)
        )

        return (
            actual.is_finite()
            and target.is_finite()
            and actual == target
        )

    except (
        InvalidOperation,
        ValueError,
        TypeError
    ):

        return False


class AgentService:

    def __init__(
        self,
        config_path=None,
        redshift_service=None
    ):

        self.root = Path(
            __file__
        ).resolve().parents[1]

        self.config_path = Path(
            config_path
            or self.root / "config"
            / "module07_agent_runtime_config.json"
        )

        self.runtime = json.loads(
            self.config_path.read_text(
                encoding="utf-8"
            )
        )

        self.settings = self.runtime["llm"]

        if self.settings["host"] != (
            "http://127.0.0.1:11434"
        ):

            raise PermissionError(
                "Only the local Ollama endpoint is supported."
            )

        self.redshift = (
            redshift_service
            if redshift_service is not None
            else RedshiftService(
                config_path=self.config_path
            )
        )

        self.lock = RLock()

        self.closed = False

        self.invocations = 0

        self.system_prompt = (
            self.runtime["agent"]["system_prompt"]
            + """

Application answering requirements:

- Answer the business question directly.
- Use approved analytics tools for factual questions.
- Never describe the structure of the tool JSON.
- Do not invent missing data.
- Distinguish purchase events from unique orders.
- Do not assume a currency.
- Clearly identify unavailable information.
- Never expose AWS credentials or internal configuration.
- When asked for only an exact count, return the count.
- Data is historical, not real-time business activity.
"""
        )

        self.model = OllamaModel(
            host=self.settings["host"],
            model_id=self.settings["model_id"],
            temperature=self.settings[
                "temperature"
            ],
            max_tokens=self.settings[
                "max_tokens"
            ],
            keep_alive=self.settings[
                "keep_alive"
            ],
            options={
                "num_ctx": self.settings[
                    "num_ctx"
                ]
            },
            additional_args={
                "think": self.settings[
                    "think"
                ]
            }
        )

    # ==================================================================
    # VERIFIED EXACT-DATE ANSWER
    # ==================================================================

    @staticmethod
    def evaluate_date_answer(
        request,
        audit,
        model_answer
    ):

        if not request.requested_date:

            return model_answer, "MODEL_WITH_TOOL_EVIDENCE"

        for entry in audit:

            if (
                entry.get("query_id") != "get_daily_sales"
                or entry.get("status") != "OK"
            ):

                continue

            for row in entry.get("rows", []):

                if row.get("event_date") != (
                    request.requested_date
                ):

                    continue

                count = row.get(
                    "purchase_events"
                )

                if type(count) is not int or count < 0:

                    continue

                normalized = (
                    model_answer
                    .replace(",", "")
                    .strip()
                )

                if re.fullmatch(
                    str(count),
                    normalized
                ):

                    return (
                        model_answer,
                        "MODEL_EXACT_VALUE_VERIFIED"
                    )

                # Deterministic fallback from verified
                # query results, never invented values.

                return (
                    f"{count:,}",
                    "VERIFIED_DATA_FALLBACK"
                )

        return (
            "The requested date could not be verified "
            "from the available analytics results.",
            "NO_VERIFIED_DATA"
        )

    # ==================================================================
    # CONTROLLED AGENT INVOCATION
    # ==================================================================

    def ask(self, question, max_queries=3):

        if not isinstance(question, str):

            raise TypeError(
                "Question must be text."
            )

        question = question.strip()

        if not question:

            raise ValueError(
                "Question cannot be empty."
            )

        if len(question) > 2000:

            raise ValueError(
                "Question exceeds 2,000 characters."
            )

        if type(max_queries) is not int:

            raise TypeError(
                "Query limit must be an integer."
            )

        if not 1 <= max_queries <= 5:

            raise ValueError(
                "Query limit must be between 1 and 5."
            )

        with self.lock:

            if self.closed:

                raise RuntimeError(
                    "Agent service has been closed."
                )

            started = time.perf_counter()

            metrics_before = (
                self.redshift.metrics()
            )

            request = AnalyticsRequest(
                self.redshift,
                question,
                max_queries=max_queries
            )

            # Each request has a new Strands agent
            # and its own analytics tool context.

            agent = Agent(
                model=self.model,
                system_prompt=self.system_prompt,
                tools=request.tools,
                callback_handler=None
            )

            model_answer = ""
            invocation_error = None

            try:

                with request:

                    self.invocations += 1

                    response = agent(
                        question
                    )

                    model_answer = str(
                        response
                    ).strip()

            except Exception as exc:

                invocation_error = (
                    type(exc).__name__
                )

            audit = list(
                request.audit
            )

            successful_tools = [
                entry
                for entry in audit
                if entry.get("status") == "OK"
            ]

            failed_tools = [
                entry
                for entry in audit
                if entry.get("status") == "ERROR"
            ]

            if invocation_error:

                status = "ERROR"

                answer = (
                    "The AI agent could not complete "
                    "the request. Check the local Ollama "
                    "service and application logs."
                )

                answer_mode = "INFERENCE_ERROR"

            elif failed_tools:

                status = "ERROR"

                answer = (
                    "An analytics query failed. "
                    "The requested business information "
                    "could not be fully verified."
                )

                answer_mode = "QUERY_ERROR"

            elif (
                not successful_tools
                or not model_answer
            ):

                status = "NO_VERIFIED_DATA"

                answer = (
                    "I could not verify this question "
                    "using the approved analytics tools. "
                    "Try asking about sales, business KPIs, "
                    "pricing, RFM segments or retention."
                )

                answer_mode = "NO_VERIFIED_DATA"

            else:

                answer, answer_mode = (
                    self.evaluate_date_answer(
                        request,
                        audit,
                        model_answer
                    )
                )

                status = (
                    "OK"
                    if answer_mode != "NO_VERIFIED_DATA"
                    else "NO_VERIFIED_DATA"
                )

            metrics_after = (
                self.redshift.metrics()
            )

            return {
                "status": status,
                "question": question,
                "answer": answer,
                "answer_mode": answer_mode,
                "framework": "Strands Agents",
                "model": self.settings["model_id"],
                "query_audit": audit,

                "tools_used": [
                    entry["query_id"]
                    for entry in successful_tools
                ],

                "query_count": len(audit),

                "aws_api_calls": (
                    metrics_after["aws_api_calls"]
                    - metrics_before["aws_api_calls"]
                ),

                "redshift_sql_statements": (
                    metrics_after["sql_statements"]
                    - metrics_before["sql_statements"]
                ),

                "request_closed": (
                    request.closed
                    and not request.active
                ),

                "elapsed_seconds": round(
                    time.perf_counter()
                    - started,
                    2
                )
            }

    # ==================================================================
    # SERVICE CLEANUP
    # ==================================================================

    def close(self):

        with self.lock:

            self.redshift.disconnect()

            self.closed = True

    def metrics(self):

        with self.lock:

            return {
                "closed": self.closed,
                "llm_invocations": self.invocations,
                "redshift": self.redshift.metrics()
            }
