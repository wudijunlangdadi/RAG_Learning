from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import FewShotPromptTemplate
from langchain_core.prompts import ChatPromptTemplate


template = PromptTemplate.from_template("我的邻居是:{lastname}, 最喜欢: {hobby}")

res = template.format(lastname = "吴彦祖", hobby = "唱跳rap")

print(res, type(res))

res2 = template.invoke({"lastname": "周杰伦", "hobby": "打篮球"})

print(res2, type(res2))