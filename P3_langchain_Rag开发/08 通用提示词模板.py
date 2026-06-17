from langchain_core.prompts import PromptTemplate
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

prompt_template = PromptTemplate.from_template(
    "我的邻居姓{name}, 刚生了{gender}, 你帮我取个名字简单回答"
)

# prompt_text = prompt_template.format(name="冠希", gender="女儿")

# res = llm.invoke(input=prompt_text)
# print(res.content)


chain = prompt_template | llm

res = chain.invoke(input={"name":"冠希", "gender": "女儿"})
print(res.content)
