from difflib import SequenceMatcher

import pytest
from chatbot import all_answers
from test_chatbot_rules import LABELS

POLICY = {
    1: "Most items can be returned within 30 days of delivery for a full refund, if they are unused and in the original packaging.",
    2: "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, if they are unused and in the original packaging.",
    3: "Items marked Final Sale cannot be returned.",
    4: "Refunds go back to the original payment method within 5 to 7 business days after we receive the returned item.",
    5: "Return shipping is free if the item is faulty or we sent the wrong item. Otherwise the customer pays for return shipping.",
}

REFERENCE = {
    "q1": POLICY[1],
    "q2": POLICY[2],
    "q3": POLICY[4],
    "q4": POLICY[5],
    "q5": POLICY[3],
}

THRESHOLD = 0.5


def similarity(item):
    reference = REFERENCE[item["id"][:2]]
    return SequenceMatcher(None, item["answer"].lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item["id"])
def test_similarity_agrees_with_my_label(item):
    score = similarity(item)
    print(f"{item['id']} score: {score:.2f}")

    assert (score >= THRESHOLD) == LABELS[item["id"]]