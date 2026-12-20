"""
Independent offline regression tests for E-Commerce Intelligence.

Run from the project root:

python -m unittest discover -s tests -p test_module09_reliability.py -v
"""

import copy
import json
import unittest

from pathlib import Path
from unittest.mock import patch

from src.agent_service import AgentService
from src.answer_validation import (
    validate_analytics_answer,
    ranking_answer,
    decimal_value,
    count_value,
)
from src.validated_agent_service import (
    ValidatedAgentService,
    apply_answer_reliability,
)


FIXTURE_PATH = (
    Path(__file__).resolve().parent
    / "fixtures"
    / "analytics_regression_fixture.json"
)

with FIXTURE_PATH.open(
    "r",
    encoding="utf-8",
) as file:

    FIXTURES = json.load(file)["query_rows"]


EXECUTIVE_QUESTION = (
    "Summarize the key executive business KPIs."
)


def make_result(question, query_ids, answer="Unverified answer"):

    audit = []

    for query_id in query_ids:

        rows = copy.deepcopy(
            FIXTURES[query_id]
        )

        audit.append({
            "query_id": query_id,
            "status": "OK",
            "rows": rows,
            "returned_row_count": len(rows),
        })

    return {
        "status": "OK",
        "question": question,
        "answer": answer,
        "answer_mode": "MODEL_WITH_TOOL_EVIDENCE",
        "query_audit": audit,
        "query_count": len(audit),
        "request_closed": True,
    }


class TestAnalyticsReliability(unittest.TestCase):

    def assert_verified(self, question, queries, values):

        original = make_result(
            question,
            queries,
        )

        result = validate_analytics_answer(
            question,
            original,
        )

        self.assertEqual(
            result["answer_mode"],
            "DETERMINISTIC_EVIDENCE_ANSWER",
        )

        for value in values:
            self.assertIn(
                value,
                result["answer"],
            )

        self.assertEqual(
            original["query_audit"],
            result["query_audit"],
        )

        self.assertNotIn(
            "$",
            result["answer"],
        )

        return result

    def test_executive_kpis(self):

        self.assert_verified(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
            [
                "109,950,743",
                "5,316,649",
                "697,470",
                "1,659,788",
                "505,152,392.77",
                "126,526,966.54",
            ],
        )

    def test_black_friday(self):

        self.assert_verified(
            "How many purchase events were recorded "
            "on November 29, 2019?",
            ["get_daily_sales"],
            ["32,107"],
        )

    def test_price_band(self):

        self.assert_verified(
            "Which price band generated the highest "
            "eligible purchase value?",
            ["get_price_performance"],
            [
                "HIGH_END",
                "150,870,855.47",
            ],
        )

    def test_rfm_segment(self):

        self.assert_verified(
            "Which RFM customer segment generated "
            "the highest purchase value?",
            ["get_rfm_segments"],
            [
                "Champions",
                "126,700,566.76",
            ],
        )

    def test_customer_retention(self):

        self.assert_verified(
            "How many October 2019 purchasing customers "
            "returned in November 2019?",
            ["get_customer_retention"],
            [
                "91,286",
                "26.30%",
            ],
        )

    def test_multi_tool_analysis(self):

        self.assert_verified(
            "Analyze executive business KPIs "
            "and customer retention together.",
            [
                "get_business_kpis",
                "get_customer_retention",
            ],
            [
                "109,950,743",
                "126,526,966.54",
                "91,286",
            ],
        )

    def test_original_numerical_defect(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
            "$12,652,696.54",
        )

        result = apply_answer_reliability(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertIn(
            "126,526,966.54",
            result["answer"],
        )

        self.assertNotIn(
            "12,652,696.54",
            result["answer"],
        )

    def test_missing_evidence(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            [],
        )

        result = validate_analytics_answer(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_duplicate_kpi(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        rows = original["query_audit"][0]["rows"]
        rows[1] = copy.deepcopy(rows[0])

        result = validate_analytics_answer(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_invalid_number(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        original["query_audit"][0]["rows"][0][
            "metric_value"
        ] = "NaN"

        result = validate_analytics_answer(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_failed_query(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        original["query_audit"][0]["status"] = (
            "ERROR"
        )

        result = validate_analytics_answer(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_unexpected_source(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        original["query_audit"][0][
            "source_table"
        ] = "unapproved.table"

        result = validate_analytics_answer(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_unclosed_request(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        original["request_closed"] = False

        result = apply_answer_reliability(
            EXECUTIVE_QUESTION,
            original,
        )

        self.assertEqual(
            result["status"],
            "ERROR",
        )

    def test_unsupported_currency(self):

        question = "Provide general sales recommendations."

        original = make_result(
            question,
            ["get_business_kpis"],
            "$500 million in revenue.",
        )

        result = apply_answer_reliability(
            question,
            original,
        )

        self.assertEqual(
            result["answer_mode"],
            "UNVERIFIED_CURRENCY_WITHHELD",
        )

    def test_unverified_model_interpretation(self):

        question = "Provide general sales recommendations."

        original = make_result(
            question,
            ["get_business_kpis"],
            "Monitor customer retention.",
        )

        result = apply_answer_reliability(
            question,
            original,
        )

        self.assertEqual(
            result["answer_mode"],
            "MODEL_INTERPRETATION_UNVERIFIED",
        )

        self.assertIn(
            "not been independently reconciled",
            result["answer"],
        )

    def test_decimal_precision(self):

        self.assertEqual(
            str(decimal_value("126526966.54")),
            "126526966.54",
        )

        self.assertEqual(
            count_value("0.00"),
            0,
        )

    def test_ranking_ties(self):

        result = ranking_answer(
            [
                {"segment": "A", "amount": "100.00"},
                {"segment": "B", "amount": "100.00"},
                {"segment": "C", "amount": "10.00"},
            ],
            "segment",
            "amount",
            "segment",
        )

        self.assertIn(
            "A, B",
            result,
        )

    def test_agent_wrapper_integration(self):

        original = make_result(
            EXECUTIVE_QUESTION,
            ["get_business_kpis"],
        )

        agent = object.__new__(
            ValidatedAgentService
        )

        with patch.object(
            AgentService,
            "ask",
            return_value=original,
        ) as upstream:

            result = agent.ask(
                EXECUTIVE_QUESTION,
                max_queries=1,
            )

            upstream.assert_called_once_with(
                EXECUTIVE_QUESTION,
                max_queries=1,
            )

        self.assertEqual(
            result["answer_mode"],
            "DETERMINISTIC_EVIDENCE_ANSWER",
        )

        self.assertTrue(
            result["request_closed"]
        )


if __name__ == "__main__":
    unittest.main()
