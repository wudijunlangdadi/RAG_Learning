from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

model = ChatOllama(model="gemma4:e4b")

messages = [
    SystemMessage(content="你是陈冠希"),
    HumanMessage(content="写一首rap，要符合你的身份"),
]

res = model.stream(input=messages)

for chunk in res:
    print(chunk.content, end="", flush=True) 
