"""
知识库
"""
import os
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

def check_md5(md5_str: str):
    """ 检查传入的md5字符串是否已经被处理过了
        return False(md5未处理)  True(已处理)
    """

    if not os.path.exists(config.md5_path):
        # if进入表示文件不存在
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path, 'r', encoding='utf-8').readlines():
            line = line.strip()  # 处理字符串前后的空格和回车
            if line == md5_str:
                return True
            
        return False
    

def save_md5(md5_str: str):
    """将传入的字符串记录到文件保存"""
    with open(config.md5_path, 'a', encoding="utf-8") as f:
        f.write(md5_str + '\n')

    

def get_string_md5(input_str: str, encoding='utf-8'):
    """将传入的字符串转换为md5字符串"""
    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    # 创建md5对象
    md5_obj = hashlib.md5()     # 得到md5对象
    md5_obj.update(str_bytes) # 更新内容（传入即将要转换的字节数组）
    md5_hex = md5_obj.hexdigest()

    return md5_hex  

class KnowledgeBaseService(object):

    def __init__(self):
        # 如果文件夹不存在则创建
        os.makedirs(config.persist_directory, exist_ok = True)
        embedding_model = OllamaEmbeddings(
        model="qwen3-embedding",          # 换成你本地 Ollama 已经下载好的模型名称
        base_url="http://localhost:11434"  # Ollama 本地服务的默认地址
    )

        self.chroma = Chroma(
            collection_name = config.collection_name, # 数据库的表名
            embedding_function = embedding_model,
            persist_directory = config.persist_directory,
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size, # 分割后的文本段最大长度
            chunk_overlap = config.chunk_overlap,   # 连续文本段之间的字符重叠数量
            separators=config.separator,    # 自然段落划分的符号
            length_function=len  # 使用python自带的len函数做长度统计
        ) # 文本分割器的对象

    def upload_by_str(self, data: str, filename):
        """将输入的字符串， 进行向量化，存入向量数据库当中"""
        # 先得到传入字符的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已经存在知识库当中"
        
        if len(data) > config.max_split_char_number:
            knowledge_chunks:list[str] = self.splitter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": "David",
        }
        
        self.chroma.add_texts(
            knowledge_chunks,
            metadatas = [metadata for _ in knowledge_chunks]
        )
        
        save_md5(md5_hex)

        return "[成功]内容已经载入向量库"
 

if __name__ == '__main__':
    service = KnowledgeBaseService()
    # 测试上传（取消注释使用）
    # r = service.upload_by_str(data="测试内容", filename="testfile")
    # print(r)

    # 查看向量库中的所有文档
    all_docs = service.chroma.get()
    print(f"文档数量: {len(all_docs['ids'])}")
    for i, (id, content) in enumerate(zip(all_docs['ids'], all_docs['documents'])):
        print(f"{i+1}. {content[:80]}...")