import pytest
from chatbot import all_answers, ask

QUESTION_1 = "Can I return a hammer I bought 3 weeks ago?"

LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": True,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question: str, answer: str) -> bool:
    q = question.lower()
    a = answer.lower()

    if "hammer" in q:
        return "30 days" in a
    if "cordless drill" in q:
        return "14" in a
    if "refund take" in q:
        return "5" in a and "7" in a and "business" in a
    if "return shipping" in q:
        return ("free" in a or "cover" in a) and "every return" not in a
    if "final sale" in q:
        return ("cannot" in a or "not eligible" in a) and "can be returned within" not in a
    return False


@pytest.mark.parametrize("item", all_answers(), ids=lambda x: x["id"])
def test_rule_check_matches_ground_truth(item):
    expected = LABELS[item["id"]]
    actual = rule_check(item["question"], item["answer"])
    assert actual is expected


def test_question_1_passes_at_least_8_of_10_runs():
    results = [ask(QUESTION_1) for _ in range(10)]
    passed_count = sum(1 for answer in results if rule_check(QUESTION_1, answer))
    assert passed_count >= 8, (
        f"Expected at least 8/10 passing answers, got {passed_count}/10: {results}"
    )