from langchain_chroma import Chroma
import config_data as config

class VectorService(object):
    def __init__(self, embedding):
        """
        嵌入模型的传入
        """
        self.embedding = embedding

        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )


    def get_retriever(self):
        """返回向量检索器, 方便加入chain"""
        return self.vector_store.as_retriever(search_kwargs={"k": config.sililarity_threshold})

if __name__ == '__main__':
    from langchain_ollama import OllamaEmbeddings

    # 1. 先初始化 embedding 模型
    ollama_emb = OllamaEmbeddings(
        model="qwen3-embedding",          # 顺便更正：目前主流是 qwen2.5-embedding
        base_url="http://localhost:11434"
    )
    
    # 2. 传入你的向量服务类
    service = VectorService(embedding=ollama_emb)
    
    # 3. 调用方法获取 retriever（注意后面的小括号）
    retriever = service.get_retriever()
    
    res = retriever.invoke("我的体重180斤, 尺码推荐")
    print(res)