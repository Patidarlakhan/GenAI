from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

model = ChatOllama(model='qwen3.5:9b', temperature=.5)

result = model.invoke("Write a 5 line poem on cricket")

print(result.content) 