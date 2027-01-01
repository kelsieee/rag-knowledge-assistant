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

TODO (week 12, step 5): compare the Langfuse traces of both versions.

## My opinion (draft, edit in my own words)

- For a three-step pipeline (search, build prompt, call model), plain code is enough: it is
  about as short, just as fast, easier to debug, and I control every step.
- LangChain cost extra lines here, because I had to wrap my own search and rebuild the
  plain outputs.
- It would start to pay off when swapping model providers often, or when the workflow
  grows into branches and loops (LangGraph, week 13).
- I would use plain code for a simple RAG endpoint and LangChain or LangGraph for
  agent-style workflows.
