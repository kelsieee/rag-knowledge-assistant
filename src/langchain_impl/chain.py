from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from src.langchain_impl.retriever import PlainSearchRetriever

SYSTEM = Path("prompts/answer_v1.txt").read_text()


def format_docs(docs):
    return "\n\n".join(
        f"[{i}] {d.metadata['title']}\n{d.page_content}"
        for i, d in enumerate(docs, 1)
    )


def build_chain():
    retriever = PlainSearchRetriever(k=5)
    prompt = ChatPromptTemplate.from_messages(
        [
            SystemMessage(content=SYSTEM),
            ("human", "Context:\n{context}\n\nQuestion: {question}"),
        ]
    )
    llm = ChatAnthropic(model="claude-haiku-5-5", max_tokens=2000)
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
