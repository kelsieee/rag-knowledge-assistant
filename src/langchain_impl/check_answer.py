from src.langchain_impl.answer import answer

text, sources, usage = answer("What does a Gather node mean in a query plan?")
print(text)
print()
for s in sources:
    print(s["passage"], s["title"], s["url"])
print("tokens:", usage.input_tokens, usage.output_tokens)
