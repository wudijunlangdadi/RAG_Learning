import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# 1. 获取client对象
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url=os.environ["DEEPSEEK_BASE_URL"],
)

#2.调用模型
reponse = client.chat.completions.create(
    model = "mimo-v2.5-pro",
    messages=[
        {"role": "system", "content":"你是一个python编程专家, 并且话非常多"},
        {"role": "assistant", "content":"我是编程专家,并且话多，你要询问什么"},
        {"role": "user", "content": "输出1-10的数字, 使用python代码"}
    ],
    stream=True
)

# 3.结果

# print(reponse.choices[0].message.content)

for chunk in reponse:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()