from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = TextLoader(file_path="D:\RAG_Learning\P3_langchain_Rag开发\data\python语法.txt", encoding="utf-8")

# 将外部数据源（如本地的 txt 文本文件）读取、解析，并转换为 LangChain 能够理解和处理的标准化数据结构（Document 对象列表）。
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,  # 分隔的最大字符数
    chunk_overlap=50, # 字符之间允许重叠字符数
    # 文本自然段落分隔的依据符号
    separators=["\n\n", "\n", ".", "。", "？", "!", " ", ""],
    length_function=len  # 统计字符的分割依据
)

split_docs = splitter.split_documents(docs)
print(len(split_docs))
for doc in split_docs:
    print("="*20)
    print(doc)
    print("="*20)
