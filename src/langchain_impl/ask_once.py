import sys

from src.langchain_impl.chain import build_chain

question = " ".join(sys.argv[1:]) or "What does a Gather node mean in a query plan?"
print(build_chain().invoke(question))
