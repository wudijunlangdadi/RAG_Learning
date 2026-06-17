import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url=os.environ["DEEPSEEK_BASE_URL"],
)

# 示例数据
example_data = {
    '新闻报道': '今日， 股市经历了一轮震荡，收到宏观紧急数据和全球贸易紧张局势的影响。投资者密切关注美联可能的政治调整，以适应市场的不确定性',
    '财务报告': '本公司财务报告显示，去年公司实现了稳步增长的盈利，同时自残负债表呈现强劲的状况',
    '公司公告': '本公司高兴的宣布完成最新一轮的并购交易收购了一家人工智能领域领先的公司',
    '分析师报告': '最新的行业分析报告支出，科技公司的创新将成为未来增长的主要推动力'
}
# 分类列表
example_types = ['新闻报道', '财务报告', '公司公告', '分析师报告']

# 提问数据
questions = [
    "今日，央行发布公告宣称降低利率",
    "ABC公司今日发布公告, 已完成对XYZ公司的股权收购",
    "公司资产负债表显示，公司还债能力强劲，现金流充足",
    "最新的分析报告指出，可再生能源预计在未来几年一九持续增长",
    "时代少年团，我们喜欢你"
]

messages = [
    {"role": "system", "content":"你是金融专家，将文本分类为['新闻报道', '财务报道', '公司公告','分析师报告'], 不清楚的分为'不清楚', 下面我会给你实例"}
]

for key, value in example_data.items():
    messages.append({"role": "user", "content":value})
    messages.append({"role": "assistant", "content":key})

# 像模型提问
for q in questions:
    reponse = client.chat.completions.create(
        model="mimo-v2.5-pro",
        messages = messages + [{"role": "user", "content": f"按照实例，回答这段文本的分类类别:{q}"}]
    )
    print(reponse.choices[0].message.content)