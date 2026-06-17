import os, json
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import message_to_dict, messages_from_dict,BaseMessage
from typing import Sequence
# message_to_dict: 单个消息对象（BaseMessage类实例） -> 字典
# message_from_dict: [字典、字典、 字典]  ->  [消息、消息、消息]
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

# 初始化模型
llm = ChatOpenAI(
    model="mimo-v2.5-pro",
    api_key=os.getenv("MIMO_API_KEY"),
    base_url=os.getenv("MIMO_BASE_URL"),
    temperature=0.8,
    top_p=0.95
)


# 继承 LangChain 的 BaseChatMessageHistory 基类，实现将聊天记录写入本地文件
class FileChatMessageHistory(BaseChatMessageHistory):
    # 初始化会话ID、存储路径、文件路径
    def __init__(self, session_id, storage_path):
        self.session_id = session_id  # 会话id
        self.storage_path = storage_path   # 不同会话id存储文件所在的文件夹路径
        # 完整文件路径
        self.file_path = os.path.join(self.storage_path, f"{self.session_id}.json")

        # 确保文件夹存在
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

    #  追加新消息并写入JSON文件
    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        all_messages = list(self.messages)
        all_messages.extend(messages)

        new_messages = [message_to_dict(message) for message in all_messages]

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(new_messages, f)

# 读取历史消息
    @property
    def messages(self) -> list[BaseMessage]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                messages_data = json.load(f)  # 返回值为字典
                return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []
        
    def clear(self) -> None:
         with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([], f)


                # 定义大模型结构
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "你需要根据会话历史回应用户问题。对话历史："),
        MessagesPlaceholder("chat_history"),
        ("human", "请回答如下问题: {input}")
    ]
)
str_parser = StrOutputParser()

def print_prompt(full_prompt):
    print("="*20, str(full_prompt), "="*20)
    return full_prompt

base_chain = prompt | print_prompt | llm | str_parser


def get_history(session_id):
    return FileChatMessageHistory(session_id, storage_path="./chat_history")


conversation_chain = RunnableWithMessageHistory(
    base_chain,
    get_history,  # 通过会话id获取类对象
    input_messages_key="input", 
    history_messages_key="chat_history"   # 历史消息注入占位符
)


if __name__ == '__main__' :
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }
    # res = conversation_chain.invoke({"input": "小明有2个猫"}, session_config)
    # print("第一次执行:", res)

    # res = conversation_chain.invoke({"input": "小陈有5个猫"}, session_config)
    # print("第二次执行:", res)

    res = conversation_chain.invoke({"input": "总共有几个宠物"}, session_config)
    print("第三次执行:", res)