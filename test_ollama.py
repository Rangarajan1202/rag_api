from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3.1")
question = "what is RAG in AI? Explain in 2 sentence"
response = llm.invoke(question)
print(response)