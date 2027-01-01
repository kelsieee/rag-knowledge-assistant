# LangChain vs plain code

Same task, two implementations of `/ask`: a hand-written version (`src/answer.py`)
and a LangChain version (`src/langchain_impl/`). Switch with `USE_LANGCHAIN=1`.

## Setup

- Same system prompt (`prompts/answer_v1.txt`), same model (`claude-haiku-5-5`), same
  `max_tokens`.
- Same retrieval: my plain `search()` wrapped as a LangChain retriever, so only the
  glue code differs.
- Same output shape: `(text, sources, usage)`, so `/ask` works with either.

## Evidence

| Measure | Plain | LangChain |
|---|---|---|
| Lines (main file) | 61 (includes Langfuse tracing, URL lookup, CLI block) | 52 |
| Lines (all files needed) | 61 | about 120 (plus 31 retriever wrapper and 39 in chain.py) |
| Latency, 5 questions | median 1.85s, mean 2.13s | median 1.54s, mean 1.90s |
| Avg output tokens | 315 | 292 |
| Live tests (5 questions plus 1 off-topic) | 6 passed | 6 passed |
| Error for a wrong model name | 27-line traceback | 53-line traceback |

Latency is equivalent within noise: 5 questions, answers of different length, and
most of the time is Claude generating text.

## What I had to work around in LangChain

- `StrOutputParser` returns only text. `/ask` also needs token counts and the stop
  reason, so I kept the full reply message and read them from it.
- Claude's reply content can be a list of blocks, so I pick out the text blocks myself,
  as in the plain version.
- My existing `search()` needed a retriever wrapper to be usable.
- Source URLs still come from my own `urls_for()` database helper.
- Langfuse tracing is built into the plain version with `@observe`. Not yet added to the
  LangChain version.

## Traces

Same question through both versions, viewed in Langfuse (1 Jan 2027):

| | Plain (`ask`) | LangChain (`ask-langchain`) |
|---|---|---|
| Steps visible | 1: the Claude call | 6: retriever, chain, prompt template, model wrapper, Claude call, top level |
| Claude call | 3.17s of 5.84s total | 2.68s of 2.84s total |
| Cost of the call | about $0.00038 | about $0.00037 |

- The plain trace does not show `search()` as its own step: 2.67s of the 5.84s is
  unexplained. It would need `@observe` on `search()`.
- LangChain's callback handler traces each step (retriever, prompt, model) with no extra
  code per step.
- The plain run looked slower only because it ran first and loaded the embedding model on
  its first search. Retrieval itself took 0.09s once warm.
- About 95% of the time in both versions is Claude generating the answer.

## My opinion (draft, edit in my own words)

- For a three-step pipeline (search, build prompt, call model), plain code is enough: it is
  about as short, just as fast, easier to debug, and I control every step.
- LangChain cost extra lines here, because I had to wrap my own search and rebuild the
  plain outputs.
- It would start to pay off when swapping model providers often, or when the workflow
  grows into branches and loops (LangGraph, week 13).
- LangChain gave step-by-step traces with no extra code; in plain code I would add
  `@observe` to each step I want to see.
- I would use plain code for a simple RAG endpoint and LangChain or LangGraph for
  agent-style workflows.
