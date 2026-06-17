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

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "你是一个边塞诗人，可以作诗"),
        MessagesPlaceholder("history"),
        ("human", "请你作一首冠绝古今的唐诗"),

    ]
)


history_data = [
    ("human", "你来写一个唐诗"),
    ("ai", "床前明月光，疑是地上霜。举头望明月，低头思故乡。"),
    ("human", "好诗好诗，再来一首"),
    ("ai", "锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
]

# 要求每一个组件都来自runnable
chain = chat_prompt_template | llm

# 通过链调用 invoke 或 stream
res = chain.invoke({"history": history_data})
print(res.content)


for chunk in chain.stream({"history": history_data}):
    print(chunk.content, end="", flush=True)