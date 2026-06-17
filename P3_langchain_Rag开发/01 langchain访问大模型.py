from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
import os

# 使用 find_dotenv() 自动查找 .env 文件路径
load_dotenv(find_dotenv())

# 初始化小米 MiMo 模型
llm = ChatOpenAI(
    model="mimo-v2.5-pro",
    api_key=os.getenv("MIMO_API_KEY"),
    base_url=os.getenv("MIMO_BASE_URL"),
    temperature=0.8,
    top_p=0.95
)

res = llm.invoke(input="你好，你是谁")

# 只打印文本内容，不打印整个对象
print(res.content)