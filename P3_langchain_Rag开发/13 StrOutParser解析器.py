from langchain_core.output_parsers import StrOutputParser

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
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

prompt = ChatPromptTemplate.from_template(
   "我领居姓:{lastname}, 刚生了{gender}, 请起名,仅告知我姓名内容。"
)

parser = StrOutputParser()

# 要求每一个组件都来自runnable
chain = prompt | llm | parser |llm

res = chain.invoke({"lastname": "张", "gender": "女儿"})

print(res.content)