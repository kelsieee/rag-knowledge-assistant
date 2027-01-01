from dotenv import load_dotenv

load_dotenv()

from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(model="claude-haiku-5-5", max_tokens=2000)
reply = llm.invoke("Say hello in five words.")
print(reply.content)
print(reply.usage_metadata)
