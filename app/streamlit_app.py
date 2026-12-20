
# ======================================================================
# AGENTIC AI E-COMMERCE INTELLIGENCE
# STREAMLIT APPLICATION
# ======================================================================

import sys
import json
from pathlib import Path
from decimal import Decimal, InvalidOperation

import pandas as pd
import streamlit as st


# ======================================================================
# PROJECT CONFIGURATION
# ======================================================================

ROOT = Path(__file__).resolve().parents[1]

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

RUNTIME_PATH = (
    ROOT / "config" / "module07_agent_runtime_config.json"
)

SNAPSHOT_PATH = (
    ROOT
    / "reports"
    / "module08"
    / "module08_dashboard_snapshot.json"
)

st.set_page_config(
    page_title="E-Commerce Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ======================================================================
# CONFIGURATION LOADING
# ======================================================================

def read_json(path):
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


try:
    runtime = read_json(RUNTIME_PATH)
    snapshot = read_json(SNAPSHOT_PATH)

except (OSError, ValueError):
    st.error(
        "Application configuration is unavailable. "
        "Complete Module 8 setup before launching."
    )
    st.stop()


if snapshot["dataset_run_id"] != runtime["dataset_run_id"]:
    st.error("Dashboard snapshot belongs to a different dataset run.")
    st.stop()


# ======================================================================
# SESSION STATE
# ======================================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "agent_service" not in st.session_state:
    st.session_state.agent_service = None

if "query_budget" not in st.session_state:
    st.session_state.query_budget = 3

if "completed_requests" not in st.session_state:
    st.session_state.completed_requests = 0


# ======================================================================
# VERIFIED DASHBOARD METRICS
# ======================================================================

def get_snapshot_metric(metric_name):

    for row in snapshot.get("rows", []):

        if not isinstance(row, dict):
            continue

        names = {
            str(value).strip().lower()
            for value in row.values()
        }

        if metric_name.lower() not in names:
            continue

        for key in ("metric_value", "value", "kpi_value"):

            if key in row:
                try:
                    value = Decimal(str(row[key]))

                    if value.is_finite():
                        return value

                except (InvalidOperation, ValueError, TypeError):
                    pass

        # Schema-independent fallback:
        # accept only one unambiguous numeric value.

        numeric_values = []

        for value in row.values():

            try:
                number = Decimal(str(value))

                if number.is_finite():
                    numeric_values.append(number)

            except (InvalidOperation, ValueError, TypeError):
                continue

        if len(numeric_values) == 1:
            return numeric_values[0]

    return None


def format_metric(value, decimals=0):

    if value is None:
        return "Unavailable"

    return f"{value:,.{decimals}f}"


# ======================================================================
# APPLICATION SESSION MANAGEMENT
# ======================================================================

def clear_conversation():

    service = st.session_state.agent_service

    if service is not None:
        try:
            service.close()
        except Exception:
            st.warning("Application session cleanup failed.")

    st.session_state.agent_service = None
    st.session_state.chat_history = []
    st.session_state.completed_requests = 0


def get_agent_service():

    if st.session_state.agent_service is None:

        # Lazy initialization:
        # importing and constructing the service only
        # when the user explicitly submits a question.

        from src.validated_agent_service import ValidatedAgentService as AgentService

        st.session_state.agent_service = AgentService(
            config_path=RUNTIME_PATH,
        )

    return st.session_state.agent_service


# ======================================================================
# SIDEBAR
# ======================================================================

with st.sidebar:

    st.header("Intelligence Workspace")

    st.caption("Local AI · Cloud analytics")

    st.divider()

    st.subheader("System")

    st.markdown("**LLM:** Qwen3 8B")
    st.markdown("**Framework:** Strands Agents")
    st.markdown("**Inference:** Local Ollama")
    st.markdown("**Warehouse:** Amazon Redshift")
    st.markdown("**Database access:** Restricted read-only role")

    st.divider()

    st.subheader("Query controls")

    st.slider(
        "Maximum analytics queries per question",
        min_value=1,
        max_value=5,
        key="query_budget",
        help=(
            "Limits approved analytics query requests. "
            "Does not represent a monetary spending limit."
        ),
    )

    st.caption(
        "Redshift is accessed only when an analytics request "
        "is submitted."
    )

    st.metric(
        "Completed requests",
        st.session_state.completed_requests,
    )

    if st.button(
        "Clear conversation",
        key="clear_history",
        width="stretch",
    ):
        clear_conversation()
        st.rerun()

    st.divider()

    st.caption(
        "Historical dataset: October–November 2019. "
        "Each question is analyzed independently."
    )


# ======================================================================
# EXECUTIVE DASHBOARD
# ======================================================================

st.title("E-Commerce Intelligence")

st.markdown(
    "Ask business questions and explore evidence retrieved "
    "by your AI analytics agent."
)

st.caption(
    "Historical dataset: October 1 – November 30, 2019"
)

st.subheader("Executive overview")

st.caption(
    "Verified dataset snapshot from the previous validation. "
    "No live database refresh is performed on page load."
)

metric_columns = st.columns(4)

metric_columns[0].metric(
    "E-commerce events",
    format_metric(
        get_snapshot_metric("total_events")
    ),
)

metric_columns[1].metric(
    "Eligible unique users",
    format_metric(
        get_snapshot_metric("eligible_unique_users")
    ),
)

metric_columns[2].metric(
    "Purchasing users",
    format_metric(
        get_snapshot_metric("purchasing_users")
    ),
)

metric_columns[3].metric(
    "Eligible purchase value",
    format_metric(
        get_snapshot_metric("eligible_purchase_value"),
        decimals=2,
    ),
)

st.caption(
    "Purchase values are reported in the dataset's original units."
)

st.divider()


# ======================================================================
# SUGGESTED BUSINESS QUESTIONS
# ======================================================================

st.subheader("Ask your analytics agent")

sample_questions = [
    (
        "Executive KPIs",
        "Summarize the key executive business KPIs.",
    ),
    (
        "Black Friday purchases",
        "How many purchase events were recorded on "
        "November 29, 2019? Return only the exact count.",
    ),
    (
        "Pricing performance",
        "Which price band generated the highest "
        "eligible purchase value?",
    ),
    (
        "Customer segmentation",
        "Which RFM customer segment generated "
        "the highest purchase value?",
    ),
    (
        "Customer retention",
        "How many October 2019 purchasing customers "
        "returned in November 2019?",
    ),
    (
        "Multi-tool analysis",
        "Analyze executive business KPIs and customer "
        "retention together.",
    ),
]

selected_question = None

sample_columns = st.columns(3)

for index, (label, question) in enumerate(sample_questions):

    with sample_columns[index % 3]:

        if st.button(
            label,
            key=f"sample_{index}",
            width="stretch",
        ):
            selected_question = question


# ======================================================================
# QUERY EVIDENCE RENDERING
# ======================================================================

def render_evidence(result):

    audit = result.get("query_audit", [])

    if not audit:
        return

    with st.expander("Data sources and query evidence", expanded=True):

        for entry in audit:

            st.markdown(
                "**" + str(
                    entry.get("query_id", "Unknown query")
                ) + "**"
            )

            st.caption(
                "Source: "
                + str(entry.get("source_table", "Unavailable"))
            )

            st.caption(
                "Query status: "
                + str(entry.get("status", "Unknown"))
            )

            rows = entry.get("rows", [])

            if entry.get("status") == "OK" and rows:

                st.dataframe(
                    pd.DataFrame(rows),
                    hide_index=True,
                    width="stretch",
                )

                # CELL 6 VISUALIZATION INTEGRATION
                from src.visualization_service import render_query_charts
                render_query_charts(entry)

            else:
                st.info("No verified records to display.")

            if entry.get("context_optimized"):

                reduction = entry.get(
                    "context_reduction_pct",
                    0,
                )

                st.caption(
                    f"Context reduction: {reduction}%"
                )

            st.divider()


# ======================================================================
# AGENT RESPONSE RENDERING
# ======================================================================

def render_assistant_response(result):

    status = result.get("status", "ERROR")

    if status == "OK":

        st.markdown(
            str(result.get("answer", ""))
        )

    else:

        st.warning(
            "A verified answer could not be generated "
            "for this question."
        )

        if result.get("answer"):
            st.text(str(result["answer"]))

    mode = result.get("answer_mode", "UNAVAILABLE")

    if mode == "VERIFIED_DATA_FALLBACK":

        st.info(
            "The exact answer was recovered directly "
            "from verified query evidence."
        )

    elif mode == "MODEL_EXACT_VALUE_VERIFIED":

        st.success(
            "The model's exact numerical answer was verified."
        )

    elif mode == "MODEL_WITH_TOOL_EVIDENCE":

        st.caption(
            "AI-generated interpretation of retrieved data. "
            "Review supporting evidence for important decisions."
        )

    execution_columns = st.columns(3)

    execution_columns[0].metric(
        "Analytics queries",
        result.get("query_count", 0),
    )

    execution_columns[1].metric(
        "Execution time",
        f"{float(result.get('elapsed_seconds') or 0):.2f}s",
    )

    execution_columns[2].metric(
        "Request closed",
        "Yes" if result.get("request_closed") else "Unverified",
    )

    render_evidence(result)


# ======================================================================
# DISPLAY CONVERSATION HISTORY
# ======================================================================

for turn in st.session_state.chat_history:

    with st.chat_message("user"):
        st.text(turn["question"])

    with st.chat_message("assistant"):
        render_assistant_response(turn["result"])


# ======================================================================
# USER QUESTION INPUT
# ======================================================================

typed_question = st.chat_input(
    "Ask about sales, pricing, customers or retention...",
    max_chars=2000,
)

question = typed_question or selected_question

if question:

    question = question.strip()

    if not question:

        st.warning("Please enter a valid business question.")

    else:

        with st.chat_message("user"):
            st.text(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Analyzing your business question..."
            ):

                try:

                    service = get_agent_service()

                    result = service.ask(
                        question,
                        max_queries=int(
                            st.session_state.query_budget
                        ),
                    )

                except Exception:

                    result = {
                        "status": "ERROR",
                        "answer": (
                            "The analytics service is unavailable. "
                            "Verify Ollama and AWS connectivity."
                        ),
                        "answer_mode": "UNAVAILABLE",
                        "query_audit": [],
                        "request_closed": False,
                    }

                    # Do not expose exception strings,
                    # credentials or internal connection details.

                    service = st.session_state.agent_service

                    if service is not None:

                        try:
                            service.close()
                        except Exception:
                            pass

                    st.session_state.agent_service = None

            render_assistant_response(result)

        st.session_state.chat_history.append(
            {
                "question": question,
                "result": result,
            }
        )

        st.session_state.completed_requests += 1
        st.rerun()
