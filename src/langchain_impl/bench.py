import statistics
import time

from src.answer import answer as plain_answer
from src.langchain_impl.answer import answer as lc_answer

QUESTIONS = [
    "What does a Gather node mean in a query plan?",
    "When can parallel query be used?",
    "What is the difference between Gather and Gather Merge?",
    "What does EXPLAIN show for a query?",
    "Why might a parallel query run with fewer workers than planned?",
]


def run(name, fn):
    fn("What is EXPLAIN?")  # warm-up, not timed
    times, outs = [], []
    for q in QUESTIONS:
        start = time.perf_counter()
        _, _, usage = fn(q)
        times.append(time.perf_counter() - start)
        outs.append(usage.output_tokens)
    print(
        f"{name:10} median {statistics.median(times):.2f}s"
        f"  mean {statistics.mean(times):.2f}s"
        f"  avg output tokens {statistics.mean(outs):.0f}"
    )


run("plain", plain_answer)
run("langchain", lc_answer)
