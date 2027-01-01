import os
import re

import pytest

from src.answer import answer as plain_answer
from src.langchain_impl.answer import answer as lc_answer

pytestmark = pytest.mark.skipif(
    os.getenv("RUN_LIVE_TESTS") != "1",
    reason="live test: set RUN_LIVE_TESTS=1 (real API calls, tiny cost)",
)

QUESTIONS = [
    "What does a Gather node mean in a query plan?",
    "When can parallel query be used?",
    "What is the difference between Gather and Gather Merge?",
    "What does EXPLAIN show for a query?",
    "Why might a parallel query run with fewer workers than planned?",
]

IMPLEMENTATIONS = [("plain", plain_answer), ("langchain", lc_answer)]


@pytest.mark.parametrize("name,fn", IMPLEMENTATIONS)
@pytest.mark.parametrize("question", QUESTIONS)
def test_answers_sensibly(name, fn, question):
    text, sources, usage = fn(question)
    assert not text.strip().startswith("I don't know")
    assert re.search(r"\[\d\]", text), "answer should cite a passage like [2]"
    assert len(sources) == 5
    assert usage.input_tokens > 0 and usage.output_tokens > 0


@pytest.mark.parametrize("name,fn", IMPLEMENTATIONS)
def test_off_topic_says_i_dont_know(name, fn):
    text, _, _ = fn("What is the capital of France?")
    assert text.strip() == "I don't know based on the provided documentation."
