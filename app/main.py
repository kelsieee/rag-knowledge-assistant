from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.answer import answer

app = FastAPI(title="rag-knowledge-assistant")


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500)


class Source(BaseModel):
    passage: int
    title: str
    url: str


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
        sources=[Source(passage=i, title=t, url=u) for i, t, u in sources],
        input_tokens=usage.input_tokens,
        output_tokens=usage.output_tokens,
    )
