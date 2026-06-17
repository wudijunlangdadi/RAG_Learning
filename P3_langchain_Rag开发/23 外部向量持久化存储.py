import os
os.environ["ANONYMIZED_TELEMETRY"] = "False"
from langchain_chroma import Chroma
from langchain_community.document_loaders import CSVLoader
from langchain_ollama import OllamaEmbeddings

# Chroma 向量数据库（轻量级)


embedding_model = OllamaEmbeddings(
    model="qwen3-embedding",          # 换成你本地 Ollama 已经下载好的模型名称
    base_url="http://localhost:11434"  # Ollama 本地服务的默认地址
)

vector_store = Chroma(
    collection_name="test",   # 当前数据向量起名，类似数据库的表名
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)

loader = CSVLoader(
    file_path="D:\RAG_Learning\P3_langchain_Rag开发\data\info.csv",
    encoding="utf-8",
    source_column="source",    # 指定本条数据的来源
)

documents = loader.load()

# vector_store.add_documents(
#     documents=documents,   # 被添加的文档， 类型：list[documents]
#     ids=["id"+str(i) for i in range(1, len(documents)+1)]  # 给添加的文档提供id(字符串)  list[str]
# )


# vector_store.delete(["id1", "id2"])

result = vector_store.similarity_search(
    query="python是不是简单易学",
    k=3,     # 检索的结果要几个
    filter={"source":"黑马程序员"}
)

print(result)