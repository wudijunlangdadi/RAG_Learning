from langchain_community.document_loaders import JSONLoader

loader = JSONLoader(
    file_path="D:\RAG_Learning\P3_langchain_Rag开发\data\stu_json_lines.json",
    jq_schema=".name",
    text_content=False, # 告知JSONloader 抽取的内容不是字符串
    json_lines=True     # 告知JSONloader 是JSONLines文件（每一行都是独立的标准JSON)
)

document = loader.load()
print(document)