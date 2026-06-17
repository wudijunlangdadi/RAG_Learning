from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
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
    SystemMessage(content="你是妓女"),
    HumanMessage(content="写一首唐诗，要符合你的身份"),
]

res = llm.stream(input=messages)

for chunk in res:
    print(chunk.content, end="", flush=True)