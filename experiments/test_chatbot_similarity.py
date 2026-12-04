from difflib import SequenceMatcher
import pytest
from chatbot import all_answers
from test_chatbot_rules import *

POLICY_REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}

SIMILARITY_THRESHOLD = 0.55


def similarity_score(answer: str, question_prefix: str) -> float:
    reference = POLICY_REFERENCES[question_prefix]
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda x: x["id"])
def test_similarity_matches_ground_truth(item):
    prefix = item["id"][:2]
    score = similarity_score(item["answer"], prefix)
    predicted_good = score >= SIMILARITY_THRESHOLD
    expected_good = LABELS[item["id"]]
    assert predicted_good is expected_good, f"{item['id']} score={score:.2f}"