import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

text = "张三，20岁，在苏州大学未来校区上学,苏州，家住山东，是一名大学生，学习人工智能"
prompt = f"把这段话里的信息抽成 JSON：{text}"

messages=[
    {"role": "system", "content": "你是一个信息抽取器，只输出 JSON，不要代码块标记，不要解释文字。JSON 必须且只能包含这些键：name, age, school, city, hometown, job, major。"},

    # few-shot：固定字段名和格式
    {"role": "user", "content": "李四，30岁，上海，产品经理"},
    {"role": "assistant", "content": '{"name":"李四","age":30,"city":"上海","job":"产品经理"}'},
    {"role": "user", "content": "王五，25岁，杭州，前端工程师"},
    {"role": "assistant", "content": '{"name":"王五","age":25,"city":"杭州","job":"前端工程师"}'},

    # 真正要抽的
    {"role": "user", "content": prompt},
]

resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=messages,
    response_format={"type": "json_object"},#内置格式
)
print(resp.choices[0].message.content)

#验证JSON格式
import json

content = resp.choices[0].message.content
try:
    data = json.loads(content)
    print("解析成功:", data)
    print("字段:", list(data.keys()))
    print("age 类型:", type(data.get("age")).__name__)
except json.JSONDecodeError as e:
    print("解析失败:", e)
    print("原文:", repr(content))