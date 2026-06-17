# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv, find_dotenv
# import os

# # 使用 find_dotenv() 自动查找 .env 文件路径
# load_dotenv(find_dotenv())

# # 初始化小米 MiMo 模型
# llm = ChatOpenAI(
#     model="mimo-v2.5-pro",
#     api_key=os.getenv("MIMO_API_KEY"),
#     base_url=os.getenv("MIMO_BASE_URL"),
#     temperature=0.8,
#     top_p=0.95
# )

# # 流式输出 - 实时打印每个 chunk
# for chunk in llm.stream(input="你好，你是谁"):
#     print(chunk.content, end = "", flush = True)
# print()  # 最后换行

from langchain_ollama import OllamaLLM

model = OllamaLLM(model="gemma4:e4b")

for chunk in model.stream(input="你是谁能做什么？"):
    print(chunk, end = "", flush =True)


