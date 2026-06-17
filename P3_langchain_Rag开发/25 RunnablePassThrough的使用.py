from langchain_openai import ChatOpenAI
from langchain_core.vectorstores import InMemoryVectorStore
from dotenv import load_dotenv, find_dotenv
from langchain_ollama import OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.documents import Document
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

def print_prompt(prompt):
    print(prompt.to_string())
    print("="*20)
    return prompt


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

# langchain中向量存储对象，有一个方法：as_retriever，可以返回一个Runnable接口的子类实例对象
# 作用类似于result = vector_store.similarity_search(input_text, k=2)
retriever = vector_store.as_retriever(search_kwargs={"k": 2})

# chain = retriever | prompt | llm | StrOutputParser()

"""
retriever:
    - 输入：用户的提问         str
    - 输出：向量库的检索结果    list[documents]
prompt:
    - 输入：用户的提问 + 向量库的检索结果  dict
    - 输出：完整的提示词                  PromptValue

"""
def format_func(docs: list[Document]):
    if not docs:
        return "无参考资料"
    
    formatted_str = "["
    for doc in docs:
        formatted_str += doc.page_content
    formatted_str += "]"

    return formatted_str

chain = (
    {"input": RunnablePassthrough(), "contest":retriever | format_func} | prompt | print_prompt | llm | StrOutputParser()
)

res = chain.invoke(input_text)
print(res)