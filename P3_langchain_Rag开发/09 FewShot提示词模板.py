from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv(find_dotenv())


# 初始化模型
llm = ChatOpenAI(
    model="mimo-v2.5-pro",
    api_key=os.getenv("MIMO_API_KEY"),
    base_url=os.getenv("MIMO_BASE_URL"),
    temperature=0.8,
    top_p=0.95
)

example_template = PromptTemplate.from_template("单词: {word}, 反义词: {antonym}")

examples_data = [
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"},
 
]

few_shot_template = FewShotPromptTemplate(
    example_prompt = example_template,  # 示例数据的模板
    examples = examples_data,  # 示例的数据（用来注入动态数据）， list
    prefix = "告知我单词的反义词，我提供如下实例：", # 示例之前的提示词
    # suffix = "基于前面的示例告诉我，{input_word}的反义词是？", # 示例之后的提示
    suffix = "基于前面的示例告诉我，{word1}和{word2}的反义词分别是？", # 示例之后的提示词
    input_variables=['word1', 'word2']  # 声明在前缀或后缀所需要注入的变量名
)

# prompt_text = few_shot_template.invoke(input={"input_word": "左"}).to_string()
# print(prompt_text)

# res = llm.invoke(input=prompt_text)
prompt = few_shot_template.invoke(input={"word1": "左", "word2": "你好"})
print("生成的 Prompt:")
print(prompt.to_string())
print("\n大模型回答:")
res = llm.invoke(prompt)
print(res.content)