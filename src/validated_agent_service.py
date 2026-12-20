"""
Reliability-enhanced E-Commerce Intelligence agent.

Extends the existing standalone agent service without changing
its database connection, query permissions or execution controls.
"""

import re
import unicodedata

from src.agent_service import AgentService
from src.answer_validation import validate_analytics_answer


def contains_currency_notation(answer):
    """
    Detect common explicit currency markers.

    This is a conservative presentation safeguard rather than
    a general-purpose financial language classifier.
    """

    if not isinstance(answer, str):
        return False

    if any(
        unicodedata.category(character) == "Sc"
        for character in answer
    ):
        return True

    currency_pattern = (
        r"\b(?:USD|EUR|GBP|INR|JPY|CNY|CAD|AUD|"
        r"CHF|NZD|SGD|AED|HKD|SEK|NOK|DKK|"
        r"dollars?|euros?|rupees?|yen|yuan|"
        r"pounds sterling)\b"
    )

    return bool(
        re.search(
            currency_pattern,
            answer,
            flags=re.IGNORECASE,
        )
    )


def apply_answer_reliability(question, result):
    """
    Apply deterministic validation after agent execution.

    No further database queries or model calls are performed.
    """

    output = validate_analytics_answer(
        question,
        result,
    )

    validation = dict(
        output.get("answer_validation", {})
    )

    output["answer_validation"] = validation

    if output.get("status") != "OK":
        return output

    answer_mode = output.get("answer_mode")
    answer = output.get("answer", "")

    if answer_mode == "DETERMINISTIC_EVIDENCE_ANSWER":

        validation["presentation_policy"] = (
            "VERIFIED_NUMERICAL_ANSWER"
        )

        return output

    if contains_currency_notation(answer):

        output["status"] = "ERROR"

        output["answer"] = (
            "The retrieved data does not establish a currency. "
            "An unsupported currency claim was detected and "
            "the generated answer has been withheld. "
            "Review the retrieved evidence or ask a more "
            "specific business KPI question."
        )

        output["error"] = output["answer"]

        output["answer_mode"] = (
            "UNVERIFIED_CURRENCY_WITHHELD"
        )

        validation["status"] = (
            "UNSUPPORTED_CURRENCY_WITHHELD"
        )

        validation["presentation_policy"] = (
            "CURRENCY_CLAIM_BLOCKED"
        )

        return output

    if answer_mode in {
        "MODEL_EXACT_VALUE_VERIFIED",
        "VERIFIED_DATA_FALLBACK",
    }:

        validation["status"] = (
            "UPSTREAM_EXACT_VALUE_VERIFIED"
        )

        validation["presentation_policy"] = (
            "EXISTING_EXACT_VALUE_VALIDATION_PRESERVED"
        )

        return output

    output["answer_mode"] = (
        "MODEL_INTERPRETATION_UNVERIFIED"
    )

    validation["status"] = (
        "MODEL_INTERPRETATION_UNVERIFIED"
    )

    validation["presentation_policy"] = (
        "EXPLICIT_MODEL_INTERPRETATION_NOTICE"
    )

    output["answer"] = (
        answer
        + "\n\n---\n"
        + "**AI interpretation:** This answer has not "
          "been independently reconciled against every "
          "numerical claim. Review the supporting evidence "
          "before relying on it. Currency has not been established."
    )

    return output


class ValidatedAgentService(AgentService):
    """
    Existing Strands agent with deterministic answer validation.

    Inherits all connection management and security behavior
    from the original AgentService.
    """

    def ask(self, question, max_queries=3):

        result = super().ask(
            question,
            max_queries=max_queries,
        )

        return apply_answer_reliability(
            question,
            result,
        )
