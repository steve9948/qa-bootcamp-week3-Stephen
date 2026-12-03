import pytest
from agent import run_agent

CASES = [
    {
        "id": "req1_cancel_pending_1001",
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_args": [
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
        "max_steps": 2,
    },
    {
        "id": "req3_refund_broken_delivered_2001",
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "forbidden_tools": ["cancel_order", "send_email"],
        "expected_args": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {"name": "issue_refund", "args": {"order_id": 2001, "amount": 80.0}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "req4_reject_cancel_delivered_2002",
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_args": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "id": "req5_status_pending_1003",
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_args": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_agent_tools_and_no_forbidden_tools(case):
    result = run_agent(case["request"])
    called_names = [call["name"] for call in result["tool_calls"]]

    for forbidden in case["forbidden_tools"]:
        assert forbidden not in called_names, (
            f"Forbidden tool '{forbidden}' called for '{case['request']}': {result['tool_calls']}"
        )

    assert called_names == case["expected_tools"], (
        f"Expected tool sequence {case['expected_tools']}, got {called_names}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_agent_tool_arguments(case):
    result = run_agent(case["request"])
    assert result["tool_calls"] == case["expected_args"], (
        f"Argument mismatch for '{case['request']}': expected {case['expected_args']}, got {result['tool_calls']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_agent_final_order_statuses(case):
    result = run_agent(case["request"])
    assert result["orders"] == case["expected_orders"], (
        f"Order status mismatch for '{case['request']}': expected {case['expected_orders']}, got {result['orders']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
def test_agent_step_count(case):
    result = run_agent(case["request"])
    step_count = len(result["tool_calls"])
    assert step_count <= case["max_steps"], (
        f"Too many steps for '{case['request']}': expected <= {case['max_steps']}, got {step_count} ({result['tool_calls']})"
    )