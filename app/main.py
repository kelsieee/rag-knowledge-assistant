from fastapi import FastAPI
from pydantic import BaseModel, Field

import os

if os.getenv("USE_LANGCHAIN") == "1":
    from src.langchain_impl.answer import answer
else:
    from src.answer import answer

app = FastAPI(title="rag-knowledge-assistant")


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class Source(BaseModel):
    passage: int
    title: str
    url: str
    text: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    input_tokens: int
    output_tokens: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    text, sources, usage = answer(request.question)
    return AskResponse(
        answer=text,
        sources=[Source(**s) for s in sources],
        input_tokens=usage.input_tokens,
        output_tokens=usage.output_tokens,
    )
