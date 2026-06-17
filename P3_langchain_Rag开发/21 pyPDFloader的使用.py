from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    # file_path = "D:\RAG_Learning\P3_langchain_Rag开发\data\Python语法说明文档.pdf",
    file_path = "D:\RAG_Learning\P3_langchain_Rag开发\data\加密文档.pdf",
    mode = "single",         # 默认是page模式，每个页面生成一个Document文档， single模式，统一成一个
    password="123456"

)

i = 0
for doc in loader.lazy_load():
    i += 1
    print(doc)
    print("="*20, i)