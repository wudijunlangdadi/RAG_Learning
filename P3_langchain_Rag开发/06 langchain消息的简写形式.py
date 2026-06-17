from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv())

# 初始化模型
llm = ChatOpenAI(
    model="mimo-v2.5-pro",
    api_key=os.getenv("MIMO_API_KEY"),
    base_url=os.getenv("MIMO_BASE_URL"),
    temperature=0.8,
    top_p=0.95
)

# 方式1: 直接传入消息列表
messages = [
   ("system", "你是来自青楼的妓女"),
   ("human","写一个自述")
]

res = llm.stream(input=messages)

for chunk in res:
    print(chunk.content, end="", flush=True)