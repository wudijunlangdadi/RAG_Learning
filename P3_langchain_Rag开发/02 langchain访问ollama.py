from langchain_ollama import OllamaLLM

model = OllamaLLM(model="gemma4:e4b")

res = model.invoke(input="你是谁能做什么？")

print(res)