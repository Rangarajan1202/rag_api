from langchain_ollama import OllamaLLM
from datetime import datetime
import time
dt = time.perf_counter()
llm = OllamaLLM(model="llama3.2:1b")
question = "what is RAG in AI? Explain in 2 sentence"
response = llm.invoke(question)
print(response)
dt1 = time.perf_counter()
execution_time  = dt1-dt
print(f" execution time {execution_time:.4f} : seconds")