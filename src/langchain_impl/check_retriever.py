from src.langchain_impl.retriever import PlainSearchRetriever

retriever = PlainSearchRetriever(k=5)
docs = retriever.invoke("What does a Gather node mean in a query plan?")
for i, d in enumerate(docs, 1):
    print(i, d.metadata["title"], round(d.metadata["distance"], 3))
