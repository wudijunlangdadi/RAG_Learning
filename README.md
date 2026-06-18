P4_RAG项目案例 README

  项目简介
  
  这是一个基于 LangChain 的 RAG（检索增强生成）系统，可以上传文档到知识库，然后通过问答的方式检索相关信息。

  项目结构
  
  P4_RAG项目案例/
  ├── app_file_uploader.py    # 文件上传应用
  ├── app_qa.py               # 问答应用
  ├── config_data.py          # 配置文件
  ├── knowledge_base.py       # 知识库管理
  ├── rag.py                  # RAG 核心逻辑
  ├── vector_stores.py        # 向量存储服务
  ├── file_history_store.py   # 聊天历史存储
  ├── data/                   # 知识库数据
  │   ├── 尺码推荐.txt
  │   ├── 洗涤养护.txt
  │   └── 颜色推荐.txt
  ├── chroma_db/              # 向量数据库
  └── chat_history/           # 聊天记录

  文件功能说明

  app_file_uploader.py

  作用： 文件上传的 Streamlit 界面

  - 提供 Web 界面让用户上传 txt/pdf/csv 文件
  - 调用 knowledge_base.py 处理上传的文件
  - 显示上传结果和状态

  ---
  app_qa.py
  
  作用： 问答系统的 Streamlit 界面

  - 提供 Web 界面让用户输入问题
  - 调用 rag.py 进行检索和回答
  - 显示对话历史

  ---
  config_data.py
  
  作用： 项目配置文件

  - md5_path：MD5 去重文件路径
  - collection_name：向量数据库集合名称（默认 "rag"）
  - persist_directory：向量数据库存储路径
  - chunk_size：文本分割大小（默认 1000 字符）
  - chunk_overlap：分割重叠大小（默认 100 字符）
  - embedding_model_name：嵌入模型名称（默认 "qwen3-embedding"）
  - chat_model_name：聊天模型名称（默认 "mimo-v2.5-pro"）

  ---
  knowledge_base.py
  
  作用： 知识库管理核心

  - check_md5()：检查文档是否已上传（防止重复）
  - save_md5()：保存文档 MD5 值
  - upload_by_str()：上传文本到知识库
    - 计算 MD5 去重
    - 文本分割
    - 向量化存储

  ---
  rag.py

  作用： RAG 检索增强生成核心
  
  - 初始化嵌入模型和聊天模型
  - 构建检索链（Retrieval Chain）
  - 格式化检索结果
  - 管理会话历史
  - 调用大模型生成回答

  ---
  vector_stores.py
  
  作用： 向量存储服务

  - 管理 Chroma 向量数据库
  - get_retriever()：获取向量检索器
  - get_all_sources()：获取所有源文件列表
  - get_document_count()：获取文档片段总数

  ---
  file_history_store.py
  
  作用： 聊天历史存储

  - 管理用户的对话历史
  - 按 session_id 存储不同用户的对话
  - 支持历史记录的读取和保存

  ---
  工作流程
  
  1. 用户上传文档 (app_file_uploader.py)
     ↓
  2. 文档处理和去重 (knowledge_base.py)
     ↓
  3. 文本分割和向量化 (vector_stores.py)
     ↓
  4. 存储到向量数据库 (chroma_db/)
     ↓
  5. 用户提问 (app_qa.py)
     ↓
  6. 检索相关文档 (rag.py)
     ↓
  7. 大模型生成回答
     ↓
  8. 返回结果给用户

  运行方式

  # 激活虚拟环境
  source .venv/bin/activate

  # 运行文件上传应用
  streamlit run app_file_uploader.py

  # 运行问答应用
  streamlit run app_qa.py
