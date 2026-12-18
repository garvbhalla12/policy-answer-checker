"""Regression tests for the examples and polarity checks."""
import pytest

from checker import check_answer
from main import DEMO


@pytest.mark.parametrize("case,expected", list(zip(DEMO, [
    "SUPPORTED", "NOT_SUPPORTED", "PARTIALLY_SUPPORTED"
])))
def test_demo_cases(case, expected):
    result = check_answer(*case)
    assert result["overall_verdict"] == expected
    assert all(item["explanation"] for item in result["claims"])


def test_negation_contradiction():
    result = check_answer("Refunds are not available.", "Refunds are available.")
    assert result["claims"][0]["verdict"] == "NOT_SUPPORTED"
    assert result["claims"][0]["evidence"] == "Refunds are not available."


def test_empty_inputs():
    assert check_answer("", "")["claims"] == []
    assert check_answer("", "Shipping is free.")["overall_verdict"] == "NOT_SUPPORTED"


def test_changed_deadline():
    result = check_answer("Returns are accepted within 30 days.",
                          "Returns are accepted within 60 days.")
    assert result["overall_verdict"] == "NOT_SUPPORTED"
