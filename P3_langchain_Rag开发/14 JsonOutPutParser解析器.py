from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder,PromptTemplate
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

str_parser = StrOutputParser()
json_parser = JsonOutputParser()

# 第一个提示词模板
first_prompt = PromptTemplate.from_template(
    "我领居姓:{lastname}, 刚生了{gender}, 请帮忙起一个名字, 并封装为json返回给我。要求key是name, value是你起的名字"
)

# 第二个提示词模板
second_prompt = PromptTemplate.from_template(
    "姓名: {name}, 请帮我解析含义"
)

chain = first_prompt | llm | json_parser | second_prompt | llm | str_parser

for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk, end="", flush=True)