from dotenv import load_dotenv

load_dotenv()

from langchain_core.callbacks import CallbackManagerForRetrieverRun
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever

from src.search import search


class PlainSearchRetriever(BaseRetriever):
    """Wraps the existing plain search() so LangChain can use it."""

    k: int = 5

    def _get_relevant_documents(
        self, query: str, *, run_manager: CallbackManagerForRetrieverRun
    ) -> list[Document]:
        rows = search(query, self.k)
        return [
            Document(
                page_content=content,
                metadata={
                    "title": title,
                    "chunk_index": chunk_index,
                    "distance": float(distance),
                },
            )
            for title, chunk_index, content, distance in rows
        ]
