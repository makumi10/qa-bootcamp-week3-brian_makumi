import pytest
from chatbot import all_answers, ask


def rule_check(question, answer):
    text = answer.lower()

    if "hammer" in question:
        return text.startswith("yes") and ("30 days" in text or "month" in text)

    if "cordless drill" in question:
        return ("14 days" in text or "two weeks" in text) and "30 days" not in text

    if "refund take" in question:
        has_days = "5 to 7" in text or "5 and 7" in text
        return has_days and "instant" not in text

    if "return shipping" in question:
        shop_pays = "we do" in text or "won't pay" in text or "we cover" in text
        return shop_pays and "you pay" not in text

    if "final sale" in question.lower():
        says_no = not text.startswith("yes") and ("not" in text or "cannot" in text)
        return says_no

    return False

LABELS = {
    "q1a": True, "q1b": True, "q1c": True, "q1d": False,
    "q2a": True, "q2b": True, "q2c": False, "q2d": False,
    "q3a": True, "q3b": True, "q3c": False, "q3d": False,
    "q4a": True, "q4b": True, "q4c": False, "q4d": False,
    "q5a": True, "q5b": True, "q5c": False, "q5d": False,
}


@pytest.mark.parametrize("item", all_answers(), ids=lambda item: item["id"])
def test_rules_agree_with_my_label(item):
    assert rule_check(item["question"], item["answer"]) == LABELS[item["id"]]


def test_question_1_passes_at_least_8_out_of_10():
    question = "Can I return a hammer I bought 3 weeks ago?"

    passing_answers = 0
    for _ in range(10):
        answer = ask(question)
        if rule_check(question, answer):
            passing_answers += 1

    assert passing_answers >= 8