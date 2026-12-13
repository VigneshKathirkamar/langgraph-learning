from langchain_ollama import ChatOllama

llm = ChatOllama(model="qwen2.5:latest", temperature=0.7)

response = llm.invoke("Explain what a neural network is in one sentence.")
print(response.content)   