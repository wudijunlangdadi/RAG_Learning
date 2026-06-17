from langchain_core.vectorstores import InMemoryVectorStore
from langchain_community.document_loaders import CSVLoader
from langchain_ollama import OllamaEmbeddings

embedding_model = OllamaEmbeddings(
    model="qwen3-embedding",          # 换成你本地 Ollama 已经下载好的模型名称
    base_url="http://localhost:11434"  # Ollama 本地服务的默认地址
)

vector_store = InMemoryVectorStore(
    embedding=embedding_model
)

loader = CSVLoader(
    file_path="D:\RAG_Learning\P3_langchain_Rag开发\data\info.csv",
    encoding="utf-8",
    source_column="source",    # 指定本条数据的来源
)

documents = loader.load()

vector_store.add_documents(
    documents=documents,   # 被添加的文档， 类型：list[documents]
    ids=["id"+str(i) for i in range(1, len(documents)+1)]  # 给添加的文档提供id(字符串)  list[str]
)


vector_store.delete(["id1", "id2"])

result = vector_store.similarity_search(
    query="python是不是简单易学",
    key=3     # 检索的结果要几个
)

print(result)