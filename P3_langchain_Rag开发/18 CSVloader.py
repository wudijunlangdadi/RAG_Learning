from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path = "D:\RAG_Learning\P3_langchain_Rag开发\data\stu.csv",
    csv_args={
        "delimiter": ",",  # 指定分隔符
        "quotechar": '"',  # 指定带有分隔符文本的引号是单引号还是双引号
        "fieldnames": ['a', 'b', 'c', 'd']
    },
    encoding = "utf-8"
)

# # 批量加载
# documents = loader.load()

# for document in documents:
#     print(type(document), document)



# 懒加载 
for document in loader.lazy_load():
    print(document)
