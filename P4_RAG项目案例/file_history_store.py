from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import message_to_dict, messages_from_dict,BaseMessage
from typing import Sequence
import os
import json

def get_history(session_id):
    return FileChatMessageHistory(session_id, storage_path="./chat_history")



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

