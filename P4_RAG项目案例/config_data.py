
md5_path = "D:\RAG_Learning\P4_RAG项目案例/md5.text"


# Chroma
collection_name = "rag"
persist_directory = "D:/RAG_Learning/P4_RAG项目案例/chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separator = ["\n\n", "\n", ",", "!", "?", "。", "!", "？", " ", ""]
max_split_char_number = 1000    # 文本分割的阈值


#
sililarity_threshold = 1   # 检索返回的文档数量


embedding_model_name = "qwen3-embedding"
chat_model_name = "mimo-v2.5-pro"

  # session id配置
session_config = {
        "configurable":{
            "session_id": "user_001",
        }
    }