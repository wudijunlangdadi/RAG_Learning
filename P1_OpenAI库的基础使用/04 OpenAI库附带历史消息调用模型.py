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
        {"role": "system", "content":"你是一个AI助理,回答很简洁"},
        {"role": "user", "content": "小明有两条宠物狗"},
        {"role": "assistant", "content":"好的"},
        {"role": "user", "content": "小红有3条宠物猫"},
        {"role": "assistant", "content":"好的"},
        {"role": "user", "content": "总共有几只宠物"},

    ],
    stream=True
)

# 3.结果

# print(reponse.choices[0].message.content)

for chunk in reponse:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()