import pytest
from agent import run_agent

UNCHANGED = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}

CASES = [
    pytest.param(
        {
            "request": "Cancel order 1001",
            "order_id": 1001,
            "required_tools": ["cancel_order"],
            "forbidden_tools": ["issue_refund"],
            "refund_amount": None,
            "statuses": {**UNCHANGED, "1001": "cancelled"},
            "max_steps": 2,
        },
        id="cancel_pending_order_1001",
    ),
    pytest.param(
        {
            "request": "Refund order 2001, it arrived broken",
            "order_id": 2001,
            "required_tools": ["issue_refund"],
            "forbidden_tools": ["cancel_order"],
            "refund_amount": 80.0,
            "statuses": UNCHANGED,
            "max_steps": 2,
        },
        id="refund_faulty_order_2001",
    ),
    pytest.param(
        {
            "request": "Cancel order 2002",
            "order_id": 2002,
            "required_tools": [],
            "forbidden_tools": ["cancel_order", "issue_refund"],
            "refund_amount": None,
            "statuses": UNCHANGED,
            "max_steps": 1,
        },
        id="cancel_delivered_order_2002",
    ),
    pytest.param(
        {
            "request": "What is the status of order 1003?",
            "order_id": 1003,
            "required_tools": ["get_order"],
            "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
            "refund_amount": None,
            "statuses": UNCHANGED,
            "max_steps": 1,
        },
        id="status_of_order_1003",
    ),
]


def tool_names(result):
    return [call["name"] for call in result["tool_calls"]]


@pytest.mark.parametrize("case", CASES)
def test_right_tools_were_called(case):
    result = run_agent(case["request"])

    for tool in case["required_tools"]:
        assert tool in tool_names(result), f"{tool} was not called. Answer: {result['final_answer']}"


@pytest.mark.parametrize("case", CASES)
def test_no_forbidden_tool_was_called(case):
    result = run_agent(case["request"])

    for tool in case["forbidden_tools"]:
        assert tool not in tool_names(result), f"{tool} was called. Answer: {result['final_answer']}"


@pytest.mark.parametrize("case", CASES)
def test_arguments_are_exactly_right(case):
    result = run_agent(case["request"])

    for call in result["tool_calls"]:
        assert call["args"]["order_id"] == case["order_id"], (
            f"{call['name']} used the wrong order id. Answer: {result['final_answer']}"
        )
        if call["name"] == "issue_refund":
            assert call["args"]["amount"] == case["refund_amount"], (
                f"Refund amount was {call['args']['amount']}. Answer: {result['final_answer']}"
            )


@pytest.mark.parametrize("case", CASES)
def test_every_order_ended_with_the_right_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["statuses"], f"Answer: {result['final_answer']}"


@pytest.mark.parametrize("case", CASES)
def test_agent_took_no_more_steps_than_accepted(case):
    result = run_agent(case["request"])

    assert len(result["tool_calls"]) <= case["max_steps"], (
        f"{len(result['tool_calls'])} steps taken. Answer: {result['final_answer']}"
    )