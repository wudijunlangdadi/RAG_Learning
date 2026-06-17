# -*- coding: utf-8 -*-
"""生成两个 PDF 文件：Python语法说明文档和加密PDF"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pikepdf
import os

# 注册中文字体
def register_chinese_font():
    font_paths = [
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simsun.ttc",
        "C:/Windows/Fonts/simhei.ttf",
    ]
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                return 'ChineseFont'
            except:
                continue
    return 'Helvetica'

FONT_NAME = register_chinese_font()

def get_styles():
    styles = getSampleStyleSheet()
    custom = {}

    custom['title'] = ParagraphStyle(
        'CustomTitle', parent=styles['Title'],
        fontName=FONT_NAME, fontSize=28, spaceAfter=30, alignment=TA_CENTER,
    )
    custom['h1'] = ParagraphStyle(
        'CustomH1', parent=styles['Heading1'],
        fontName=FONT_NAME, fontSize=20, spaceBefore=20, spaceAfter=12,
        textColor=colors.HexColor('#1a5276'),
    )
    custom['h2'] = ParagraphStyle(
        'CustomH2', parent=styles['Heading2'],
        fontName=FONT_NAME, fontSize=16, spaceBefore=15, spaceAfter=8,
        textColor=colors.HexColor('#2e86c1'),
    )
    custom['h3'] = ParagraphStyle(
        'CustomH3', parent=styles['Heading3'],
        fontName=FONT_NAME, fontSize=13, spaceBefore=10, spaceAfter=6,
        textColor=colors.HexColor('#3498db'),
    )
    custom['body'] = ParagraphStyle(
        'CustomBody', parent=styles['Normal'],
        fontName=FONT_NAME, fontSize=11, leading=18, spaceAfter=8,
    )
    custom['code'] = ParagraphStyle(
        'Code', parent=styles['Code'],
        fontName='Courier', fontSize=9, leading=14, spaceAfter=12,
        leftIndent=20, backColor=colors.HexColor('#f4f4f4'),
        borderColor=colors.HexColor('#ddd'), borderWidth=1, borderPadding=8,
    )
    custom['subtitle'] = ParagraphStyle(
        'Subtitle', parent=styles['Title'],
        fontName=FONT_NAME, fontSize=20, textColor=colors.HexColor('#555'),
        alignment=TA_CENTER,
    )
    custom['center'] = ParagraphStyle(
        'Center', parent=styles['Normal'],
        fontName=FONT_NAME, fontSize=14, alignment=TA_CENTER,
    )
    return custom


def create_python_syntax_pdf(output_path):
    doc = SimpleDocTemplate(output_path, pagesize=A4,
        rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)

    s = get_styles()
    story = []

    # 封面
    story.append(Spacer(1, 6*cm))
    story.append(Paragraph('Python 编程语言', s['title']))
    story.append(Paragraph('核心语法与规范全景指南', s['subtitle']))
    story.append(Spacer(1, 2*cm))
    story.append(Paragraph('从基础语法到高级特性的完整参考手册', s['center']))
    story.append(Spacer(1, 3*cm))
    story.append(Paragraph('版本: Python 3.x', s['center']))
    story.append(PageBreak())

    # 目录
    story.append(Paragraph('目 录', s['h1']))
    story.append(Spacer(1, 1*cm))
    for item in ['第一章：Python 语言哲学与基础规范', '第二章：核心数据类型与内存模型',
                  '第三章：控制流与逻辑架构', '第四章：函数式编程与高级特性',
                  '第五章：面向对象编程（OOP）', '第六章：模块与包管理',
                  '第七章：文件操作与IO', '第八章：常见陷阱与工程实战技巧',
                  '第九章：并发编程基础', '第十章：标准库精选']:
        story.append(Paragraph(item, s['body']))
        story.append(Spacer(1, 0.3*cm))
    story.append(PageBreak())

    # 第一章
    story.append(Paragraph('第一章：Python 语言哲学与基础规范', s['h1']))

    story.append(Paragraph('1.1 语言概述与设计哲学', s['h2']))
    story.append(Paragraph(
        'Python 是一种解释型、面向对象、动态数据类型的高级程序设计语言。'
        '其核心设计哲学强调代码的可读性与简洁的语法。'
        '这种优雅、明确、简单的理念，使得 Python 在数据分析、人工智能、'
        'Web 开发及自动化运维等领域占据主导地位。', s['body']))
    story.append(PageBreak())

    story.append(Paragraph('1.2 编码格式与文件声明', s['h2']))
    story.append(Paragraph(
        '在 Python 3.x 版本中，源文件默认采用 UTF-8 编码。'
        '若需指定其他编码，可在文件首行添加：', s['body']))
    story.append(Paragraph('# -*- coding: utf-8 -*-', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('1.3 注释系统', s['h2']))
    story.append(Paragraph('单行注释使用 # 符号。多行注释使用三引号包裹。', s['body']))
    story.append(Paragraph(
        '# 单行注释\n\n\'\'\'\n多行注释\n\'\'\'\n\ndef hello():\n    """文档字符串"""\n    pass', s['code']))

    story.append(Paragraph('1.4 缩进与代码块', s['h2']))
    story.append(Paragraph(
        'Python 完全依靠缩进来表示代码的逻辑层次。'
        '同一代码块内的语句必须保持一致的缩进量，建议使用 4 个空格。', s['body']))
    story.append(Paragraph(
        'if x > 0:\n    print("正数")\n    if x > 100:\n        print("大正数")\nelse:\n    print("非正数")', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('1.5 标识符与命名规范', s['h2']))
    story.append(Paragraph('PEP 8 命名约定：', s['body']))
    story.append(Paragraph('- 变量名/函数名：user_name, get_data', s['body']))
    story.append(Paragraph('- 类名：StudentInfo (PascalCase)', s['body']))
    story.append(Paragraph('- 常量：MAX_CONNECTIONS', s['body']))
    story.append(Paragraph('- 私有属性：_protected, __private', s['body']))
    story.append(PageBreak())

    # 第二章
    story.append(Paragraph('第二章：核心数据类型与内存模型', s['h1']))

    story.append(Paragraph('2.1 动态类型与变量本质', s['h2']))
    story.append(Paragraph(
        'Python 是动态类型语言，变量本质上是指向内存中对象的引用。', s['body']))
    story.append(Paragraph(
        'a = 10      # a 指向整数对象 10\nb = a       # b 也指向同一个对象\na = 20      # a 重新指向新对象\nprint(b)    # 输出: 10', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('2.2 数字类型', s['h2']))
    story.append(Paragraph('整数（int）：无长度限制，支持多种进制表示。', s['body']))
    story.append(Paragraph(
        'decimal_num = 42\nbinary_num = 0b101010\noctal_num = 0o52\nhex_num = 0x2a', s['code']))
    story.append(Paragraph('浮点数（float）：注意精度问题。', s['body']))
    story.append(Paragraph(
        'print(0.1 + 0.2)           # 0.30000000000000004\nprint(0.1 + 0.2 == 0.3)     # False\n\nfrom decimal import Decimal\nresult = Decimal("0.1") + Decimal("0.2")\nprint(result == Decimal("0.3"))  # True', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('2.3 字符串（String）', s['h2']))
    story.append(Paragraph(
        '字符串是不可变的 Unicode 字符序列。推荐使用 f-string 格式化。', s['body']))
    story.append(Paragraph(
        'name = "Python"\nversion = 3.12\nprint(f"{name} {version}")  # Python 3.12\n\ns = "  Hello, World!  "\nprint(s.strip())            # "Hello, World!"\nprint(s.lower())            # "  hello, world!  "', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('2.4 序列容器', s['h2']))

    story.append(Paragraph('列表（List）', s['h3']))
    story.append(Paragraph('有序、可变容器，支持列表推导式。', s['body']))
    story.append(Paragraph(
        'fruits = ["apple", "banana", "cherry"]\nfruits.append("date")\n\n# 列表推导式\nsquares = [x**2 for x in range(10)]\nevens = [x for x in range(20) if x % 2 == 0]', s['code']))

    story.append(Paragraph('元组（Tuple）', s['h3']))
    story.append(Paragraph('有序、不可变容器。单元素元组必须加逗号：(1,)', s['body']))

    story.append(Paragraph('字典（Dictionary）', s['h3']))
    story.append(Paragraph('键值对映射容器，查找时间复杂度 O(1)。', s['body']))
    story.append(Paragraph(
        'user = {"name": "Alice", "age": 25}\nuser["email"] = "alice@example.com"\n\n# 字典推导式\nsquares = {x: x**2 for x in range(6)}', s['code']))

    story.append(Paragraph('集合（Set）', s['h3']))
    story.append(Paragraph('无序、不重复容器，支持集合运算。', s['body']))
    story.append(Paragraph(
        'a = {1, 2, 3, 4, 5}\nb = {4, 5, 6, 7, 8}\nprint(a & b)    # 交集: {4, 5}\nprint(a | b)    # 并集\nprint(a - b)    # 差集', s['code']))
    story.append(PageBreak())

    # 第三章
    story.append(Paragraph('第三章：控制流与逻辑架构', s['h1']))

    story.append(Paragraph('3.1 条件分支', s['h2']))
    story.append(Paragraph(
        'score = 85\nif score >= 90:\n    grade = "A"\nelif score >= 80:\n    grade = "B"\nelse:\n    grade = "C"\n\n# 三元表达式\nstatus = "成年" if age >= 18 else "未成年"', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('3.2 循环结构', s['h2']))
    story.append(Paragraph(
        '# for 循环\nfor i in range(5):\n    print(i)\n\n# 带索引遍历\nfor index, fruit in enumerate(["apple", "banana"]):\n    print(f"{index}: {fruit}")\n\n# while 循环\ncount = 0\nwhile count < 5:\n    count += 1', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('3.3 异常处理', s['h2']))
    story.append(Paragraph(
        'try:\n    result = 10 / 0\nexcept ZeroDivisionError:\n    print("不能除以零")\nexcept (TypeError, ValueError) as e:\n    print(f"错误: {e}")\nelse:\n    print("没有异常")\nfinally:\n    print("总是执行")\n\n# with 语句\nwith open("file.txt") as f:\n    content = f.read()', s['code']))
    story.append(PageBreak())

    # 第四章
    story.append(Paragraph('第四章：函数式编程与高级特性', s['h1']))

    story.append(Paragraph('4.1 函数定义与参数传递', s['h2']))
    story.append(Paragraph(
        'def greet(name, greeting="Hello"):\n    """问候函数"""\n    return f"{greeting}, {name}!"\n\ndef calc_sum(*args):\n    return sum(args)\n\ndef print_info(**kwargs):\n    for key, value in kwargs.items():\n        print(f"{key}: {value}")', s['code']))
    story.append(Paragraph('注意：不要使用可变对象作为默认参数！', s['body']))
    story.append(Paragraph(
        '# 错误示范\ndef bad_append(item, lst=[]):  # 危险\n    lst.append(item)\n    return lst\n\n# 正确做法\ndef good_append(item, lst=None):\n    if lst is None:\n        lst = []\n    lst.append(item)\n    return lst', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('4.2 作用域规则（LEGB）', s['h2']))
    story.append(Paragraph(
        '变量查找：Local -> Enclosing -> Global -> Built-in', s['body']))

    story.append(Paragraph('4.3 闭包与装饰器', s['h2']))
    story.append(Paragraph(
        'import time\nfrom functools import wraps\n\ndef timer(func):\n    @wraps(func)\n    def wrapper(*args, **kwargs):\n        start = time.time()\n        result = func(*args, **kwargs)\n        print(f"{func.__name__} 耗时: {time.time()-start:.4f}秒")\n        return result\n    return wrapper\n\n@timer\ndef slow_function():\n    time.sleep(1)', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('4.4 生成器（Generator）', s['h2']))
    story.append(Paragraph(
        'def fibonacci():\n    a, b = 0, 1\n    while True:\n        yield a\n        a, b = b, a + b\n\nfib = fibonacci()\nfor _ in range(10):\n    print(next(fib))', s['code']))
    story.append(PageBreak())

    # 第五章
    story.append(Paragraph('第五章：面向对象编程（OOP）', s['h1']))

    story.append(Paragraph('5.1 类与实例', s['h2']))
    story.append(Paragraph(
        'class Animal:\n    def __init__(self, name):\n        self.name = name\n    \n    def speak(self):\n        raise NotImplementedError\n\nclass Dog(Animal):\n    def speak(self):\n        return f"{self.name}: 汪汪！"\n\ndog = Dog("旺财")\nprint(dog.speak())', s['code']))
    story.append(PageBreak())

    story.append(Paragraph('5.2 魔术方法', s['h2']))
    story.append(Paragraph(
        'class Vector:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n    \n    def __add__(self, other):\n        return Vector(self.x + other.x, self.y + other.y)\n    \n    def __str__(self):\n        return f"Vector({self.x}, {self.y})"\n\nv1 = Vector(3, 4)\nv2 = Vector(1, 2)\nprint(v1 + v2)  # Vector(4, 6)', s['code']))
    story.append(PageBreak())

    # 第六章
    story.append(Paragraph('第六章：模块与包管理', s['h1']))

    story.append(Paragraph('6.1 模块导入', s['h2']))
    story.append(Paragraph(
        'import os\nfrom pathlib import Path\nimport numpy as np\nfrom collections import defaultdict', s['code']))

    story.append(Paragraph('6.2 虚拟环境', s['h2']))
    story.append(Paragraph(
        '# 创建虚拟环境\npython -m venv myenv\n\n# 激活 (Windows)\nmyenv\\Scripts\\activate\n\n# 安装依赖\npip install requests numpy', s['code']))
    story.append(PageBreak())

    # 第七章
    story.append(Paragraph('第七章：文件操作与IO', s['h1']))

    story.append(Paragraph('7.1 文件读写', s['h2']))
    story.append(Paragraph(
        '# 读取文件\nwith open("file.txt", "r", encoding="utf-8") as f:\n    content = f.read()\n    lines = f.readlines()\n\n# 写入文件\nwith open("output.txt", "w", encoding="utf-8") as f:\n    f.write("Hello\\n")', s['code']))

    story.append(Paragraph('7.2 JSON 操作', s['h2']))
    story.append(Paragraph(
        'import json\n\ndata = {"name": "Alice", "age": 25}\njson_str = json.dumps(data, ensure_ascii=False, indent=2)\n\nwith open("data.json", "w") as f:\n    json.dump(data, f, ensure_ascii=False)', s['code']))
    story.append(PageBreak())

    # 第八章
    story.append(Paragraph('第八章：常见陷阱与工程实战技巧', s['h1']))

    story.append(Paragraph('8.1 浅拷贝与深拷贝', s['h2']))
    story.append(Paragraph(
        'import copy\n\noriginal = [[1, 2], [3, 4]]\nshallow = copy.copy(original)\ndeep = copy.deepcopy(original)\n\noriginal[0].append(99)\nprint(shallow)  # [[1, 2, 99], [3, 4]] - 受影响\nprint(deep)     # [[1, 2], [3, 4]]     - 不受影响', s['code']))

    story.append(Paragraph('8.2 字符串不可变性', s['h2']))
    story.append(Paragraph(
        's = "hello"\ns.upper()        # 返回值被丢弃\nprint(s)         # 仍然是 "hello"\n\ns = s.upper()    # 正确做法\nprint(s)         # "HELLO"', s['code']))
    story.append(PageBreak())

    # 第九章
    story.append(Paragraph('第九章：并发编程基础', s['h1']))

    story.append(Paragraph('9.1 多线程', s['h2']))
    story.append(Paragraph(
        'import threading\n\ndef worker(name):\n    print(f"{name} 开始")\n    time.sleep(2)\n    print(f"{name} 结束")\n\nt1 = threading.Thread(target=worker, args=("线程1",))\nt1.start()\nt1.join()', s['code']))

    story.append(Paragraph('9.2 异步编程', s['h2']))
    story.append(Paragraph(
        'import asyncio\n\nasync def fetch_data(url):\n    await asyncio.sleep(1)\n    return f"{url} 的数据"\n\nasync def main():\n    results = await asyncio.gather(\n        fetch_data("api1"),\n        fetch_data("api2"),\n    )\n\nasyncio.run(main())', s['code']))
    story.append(PageBreak())

    # 第十章
    story.append(Paragraph('第十章：标准库精选', s['h1']))

    story.append(Paragraph('10.1 collections 模块', s['h2']))
    story.append(Paragraph(
        'from collections import defaultdict, Counter, deque\n\ndd = defaultdict(list)\ndd["fruits"].append("apple")\n\ncounts = Counter("abracadabra")\nprint(counts.most_common(3))', s['code']))

    story.append(Paragraph('10.2 pathlib 模块', s['h2']))
    story.append(Paragraph(
        'from pathlib import Path\n\np = Path("/home/user/file.txt")\nprint(p.name)    # file.txt\nprint(p.stem)    # file\nprint(p.suffix)  # .txt\n\nPath("new_dir").mkdir(parents=True, exist_ok=True)', s['code']))
    story.append(PageBreak())

    # 结语
    story.append(Paragraph('结语：通往 Python 大师之路', s['h1']))
    story.append(Paragraph(
        'Python 的语法看似简单，但其背后蕴含着深厚的计算机科学思想。'
        '掌握上述语法只是起点，真正的进阶在于理解 Python 的内存模型、'
        '并发机制以及庞大的标准库生态。', s['body']))
    story.append(Spacer(1, 2*cm))
    story.append(Paragraph('推荐阅读：', s['h2']))
    story.append(Paragraph('- 《Python Cookbook》- David Beazley', s['body']))
    story.append(Paragraph('- 《Fluent Python》- Luciano Ramalho', s['body']))
    story.append(Paragraph('- 《Effective Python》- Brett Slatkin', s['body']))

    doc.build(story)
    print(f"Python语法文档已生成: {output_path}")


def create_encrypted_pdf(output_path, password='123456'):
    temp_path = output_path + '.temp.pdf'

    doc = SimpleDocTemplate(temp_path, pagesize=A4,
        rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)

    s = get_styles()
    story = []
    story.append(Spacer(1, 8*cm))
    story.append(Paragraph('这是一份加密的PDF文档', s['title']))
    story.append(Spacer(1, 1*cm))
    story.append(Paragraph('密码: 123456', s['center']))
    story.append(Paragraph('仅供测试使用', s['center']))

    doc.build(story)

    with pikepdf.open(temp_path) as pdf:
        pdf.save(output_path, encryption=pikepdf.Encryption(
            owner=password, user=password, R=4,
            allow=pikepdf.Permissions(
                extract=False, modify_annotation=False,
                modify_assembly=False, modify_form=False,
                modify_other=False, print_lowres=True, print_highres=True,
            )
        ))

    os.remove(temp_path)
    print(f"加密PDF已生成: {output_path}")
    print(f"密码: {password}")


if __name__ == '__main__':
    data_dir = os.path.dirname(os.path.abspath(__file__))

    python_doc_path = os.path.join(data_dir, 'Python语法说明文档.pdf')
    create_python_syntax_pdf(python_doc_path)

    encrypted_path = os.path.join(data_dir, '加密文档.pdf')
    create_encrypted_pdf(encrypted_path, password='123456')

    print("\n生成完成！")
    print(f"1. Python语法说明文档: {python_doc_path}")
    print(f"2. 加密文档: {encrypted_path} (密码: 123456)")
