from langchain_openai import ChatOpenAI
from langchain_core.vectorstores import InMemoryVectorStore
from dotenv import load_dotenv, find_dotenv
from langchain_ollama import OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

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

prompt = ChatPromptTemplate(
    [
        ("system", "以我提供的已知资料参考为主，简洁和专业的回答用户的问题。参考资料:{context}。"),
        ("user", "用户提问:{input}")
    ]
)

embedding_model = OllamaEmbeddings(
    model="qwen3-embedding",          # 换成你本地 Ollama 已经下载好的模型名称
    base_url="http://localhost:11434"  # Ollama 本地服务的默认地址
)

vector_store = InMemoryVectorStore(embedding=embedding_model)

vector_store.add_texts(["减肥就是要少吃多练", "在减脂期间吃东西很重要，清淡少油控制卡路里并运动起来", "跑步是很好的运动"])


input_text = "怎么减肥"

# 检索向量库
result = vector_store.similarity_search(input_text, k=2)
reference_text = "["
for doc in result:
    reference_text += doc.page_content
reference_text += "]"

def print_prompt(prompt):
    print(prompt.to_string())
    print("="*20)
    return prompt

chain = prompt | print_prompt | llm | StrOutputParser()

res = chain.invoke({"input": input_text, "context": reference_text})
print(res)