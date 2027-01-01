from langfuse import get_client

from src.answer import answer as plain_answer
from src.langchain_impl.answer import answer as lc_answer

QUESTION = "What does a Gather node mean in a query plan?"
plain_answer(QUESTION)
lc_answer(QUESTION)
get_client().flush()
print("sent two traces: ask (plain) and ask-langchain")
