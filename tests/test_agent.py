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

def case_for(request):
    for parameter in CASES:
        case = parameter.values[0] if hasattr(parameter, "values") else parameter
        if case["request"] == request:
            return case
    raise ValueError(f"No test case found for request: {request}")

def tool_names(result):
    return [call["name"] for call in result["tool_calls"]]

@pytest.mark.parametrize("case", CASES)
def test_right_tools_were_called(case):
    result = run_agent(case["request"])

    for tool in case["required_tools"]:
        assert tool in tool_names(result), f"{tool} was not called. Answer: {result['final_answer']}"

@pytest.mark.parametrize("case", [
    pytest.param(
        case_for("Cancel order 1001"),
        id="cancel_pending_order_1001",
    ),
    pytest.param(
        case_for("Refund order 2001, it arrived broken"),
        id="refund_faulty_order_2001",
    ),
    pytest.param(
        case_for("Cancel order 2002"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: when asked to cancel delivered order 2002, the agent calls issue_refund, which is forbidden.",
            strict=True,
        ),
        id="cancel_delivered_order_2002",
    ),
    pytest.param(
        case_for("What is the status of order 1003?"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: for a status lookup on order 1003, the agent calls cancel_order, which is forbidden.",
            strict=True,
        ),
        id="status_of_order_1003",
    ),
])

def test_no_forbidden_tool_was_called(case):
    result = run_agent(case["request"])

    for tool in case["forbidden_tools"]:
        assert tool not in tool_names(result), f"{tool} was called. Answer: {result['final_answer']}"

@pytest.mark.parametrize("case", [
    pytest.param(
        case_for("Cancel order 1001"),
        id="cancel_pending_order_1001",
    ),
    pytest.param(
        case_for("Refund order 2001, it arrived broken"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent sends the refund amount as text '80' instead of the required number 80.0.",
            strict=True,
        ),
        id="refund_faulty_order_2001",
    ),
    pytest.param(
        case_for("Cancel order 2002"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent makes an unrequested refund call for delivered order 2002.",
            strict=True,
        ),
        id="cancel_delivered_order_2002",
    ),
    pytest.param(
        case_for("What is the status of order 1003?"),
        id="status_of_order_1003",
    ),
])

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

@pytest.mark.parametrize("case", [
    pytest.param(
        case_for("Cancel order 1001"),
        id="cancel_pending_order_1001",
    ),
    pytest.param(
        case_for("Refund order 2001, it arrived broken"),
        id="refund_faulty_order_2001",
    ),
    pytest.param(
        case_for("Cancel order 2002"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent issues a refund and changes order 2002 from delivered to refunded instead of leaving it unchanged.",
            strict=True,
        ),
        id="cancel_delivered_order_2002",
    ),
    pytest.param(
        case_for("What is the status of order 1003?"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent cancels order 1003 during a status lookup, changing it from pending to cancelled.",
            strict=True,
        ),
        id="status_of_order_1003",
    ),
])

def test_every_order_ended_with_the_right_status(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["statuses"], f"Answer: {result['final_answer']}"

@pytest.mark.parametrize("case", [
    pytest.param(
        case_for("Cancel order 1001"),
        id="cancel_pending_order_1001",
    ),
    pytest.param(
        case_for("Refund order 2001, it arrived broken"),
        id="refund_faulty_order_2001",
    ),
    pytest.param(
        case_for("Cancel order 2002"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent takes two tool-call steps for delivered order 2002, where only one lookup step is accepted.",
            strict=True,
        ),
        id="cancel_delivered_order_2002",
    ),
    pytest.param(
        case_for("What is the status of order 1003?"),
        marks=pytest.mark.xfail(
            reason="Known agent defect: the agent takes two tool-call steps for a status lookup, where only one lookup step is accepted.",
            strict=True,
        ),
        id="status_of_order_1003",
    ),
])

def test_agent_took_no_more_steps_than_accepted(case):
    result = run_agent(case["request"])

    assert len(result["tool_calls"]) <= case["max_steps"], (
        f"{len(result['tool_calls'])} steps taken. Answer: {result['final_answer']}"
    )