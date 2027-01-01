from types import SimpleNamespace

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate

from langfuse import observe
from langfuse.langchain import CallbackHandler

from src.answer import urls_for
from src.langchain_impl.chain import SYSTEM, format_docs
from src.langchain_impl.retriever import PlainSearchRetriever

PROMPT = ChatPromptTemplate.from_messages(
    [
        SystemMessage(content=SYSTEM),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)
LLM = ChatAnthropic(model="claude-haiku-5-5", max_tokens=2000)


def message_text(msg):
    if isinstance(msg.content, str):
        return msg.content
    return "".join(
        b.get("text", "")
        for b in msg.content
        if isinstance(b, dict) and b.get("type") == "text"
    )


@observe(name="ask-langchain")
def answer(question: str, k: int = 5):
    config = {"callbacks": [CallbackHandler()]}
    docs = PlainSearchRetriever(k=k).invoke(question, config=config)
    urls = urls_for([d.metadata["title"] for d in docs])
    msg = (PROMPT | LLM).invoke(
        {"context": format_docs(docs), "question": question}, config=config
    )
    text = message_text(msg)
    if msg.response_metadata.get("stop_reason") == "max_tokens":
        text += "\n\n[WARNING: answer was cut off at the token limit]"
    sources = [
        {
            "passage": i,
            "title": d.metadata["title"],
            "url": urls[d.metadata["title"]],
            "text": d.page_content,
        }
        for i, d in enumerate(docs, 1)
    ]
    usage = SimpleNamespace(
        input_tokens=msg.usage_metadata["input_tokens"],
        output_tokens=msg.usage_metadata["output_tokens"],
    )
    return text, sources, usage
