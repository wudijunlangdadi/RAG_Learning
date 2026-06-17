from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda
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

str_parser = StrOutputParser()

first_prompt = PromptTemplate.from_template(
    "我领居姓:{lastname}, 刚生了{gender}, 请帮忙起一个名字, 仅返回一个名字，不需要其他"
)

second_prompt = PromptTemplate.from_template(
    "姓名{name}, 请帮我解析含义"
)

my_func = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})

chain = first_prompt | llm | my_func | second_prompt | llm | str_parser

for chunk in chain.stream({"lastname":"张", "gender":"女儿" }):
    print(chunk, end="", flush = True)  