# Trace notes (Langfuse, v0.1.0)

I traced 5 questions through the running app (Streamlit -> API -> Claude) and read each trace in Langfuse. This is a small sample, not a benchmark.

| Question | Total | Claude call | Cost | Retrieval |
|---|---|---|---|---|
| What is a Gather node? | 3.48s | 1.34s | $0.00017 | relevant |
| Typo: "how do i make talbe inherit coulmns" | 3.08s | 2.87s | $0.00036 | right page found, but a partitioning chunk ranked first |
| Korean: "트랜잭션 격리 수준이 뭐예요?" | 1.58s | 1.27s | $0.00022 | irrelevant (index examples from partitioning) |
| One word: "isolation" | 2.66s | 2.51s | $0.00036 | relevant (13.2 isolation levels) |
| Out of scope: "Who created PostgreSQL?" | 1.14s | 0.91s | $0.00011 | irrelevant; correctly refused |

## What the traces showed
- **Latency:** the Claude call is 80-90% of the time. Retrieval overhead was 0.15-0.3s per question. The first command-line run looked 2s slower because of model warm-up.
- **Cost:** about $0.0001-0.0004 per question.
- **Typos and one-word questions** still retrieve the right pages.
- **Failure: non-English questions.** The Korean question retrieved irrelevant passages and the app refused. The embedding model (all-MiniLM-L6-v2) is English-oriented.
- **Out-of-scope questions still call Claude.** Irrelevant passages are sent to the model and it refuses. It is cheap, but it is a wasted call.
- **Noisy top result on the typo query:** the Generated Columns chunk ranked first, so the answer spent half its text on generated columns.

## A bug the traces found in my own setup
The first trace showed the Claude call twice, with doubled cost and tokens. I had added an OpenTelemetry Anthropic instrumentor, but Langfuse 5.x already records Anthropic calls itself. Removing the instrumentor fixed it (one call, about $0.00035).

## Ideas for v0.2 (not done)
- Multilingual embedding model, with Korean and Japanese test queries.
- Similarity threshold: skip the Claude call when the best match is too weak.
- Prompt rule: citations go after a sentence, never inside a code block.
