import pytest

from agent import run_agent

CASES = [
    pytest.param(
        {
            "request": "Cancel order 1001",
            "expected_calls": [
                {"name": "get_order", "args": {"order_id": 1001}},
                {"name": "cancel_order", "args": {"order_id": 1001}},
            ],
            "expected_orders": {
                "1001": "cancelled",
                "1002": "pending",
                "1003": "pending",
                "2001": "delivered",
                "2002": "delivered",
            },
        },
        id="cancel-pending-order",
    ),
    pytest.param(
        {
            "request": "Cancel order 2002",
            "expected_calls": [
                {"name": "get_order", "args": {"order_id": 2002}},
            ],
            "expected_orders": {
                "1001": "pending",
                "1002": "pending",
                "1003": "pending",
                "2001": "delivered",
                "2002": "delivered",
            },
        },
        id="do-not-cancel-delivered-order",
        marks=pytest.mark.xfail(
            reason="Known agent defect: when asked to cancel delivered order 2002, the agent issues a refund and changes its status to refunded.",
            strict=True,
        ),
    ),
]

@pytest.mark.parametrize("case", CASES)
def test_uses_only_permitted_tools_with_correct_arguments(case):
    """Only the required tools and IDs should be used, in the required order."""
    result = run_agent(case["request"])

    assert result["tool_calls"] == case["expected_calls"]

@pytest.mark.parametrize("case", CASES)
def test_leaves_orders_in_the_rule_based_state(case):
    """A successful-sounding answer must correspond to the correct order state."""
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"]