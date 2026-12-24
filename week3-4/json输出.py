import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

from pydantic import BaseModel

class Person(BaseModel):
    name: str
    age: int
    school: str
    city: str
    hometown: str
    job: str
    major: str

text = "张三，20岁，在苏州大学未来校区上学,苏州，家住山东，是一名大学生，学习人工智能"
prompt = f"把这段话里的信息抽成 JSON：{text}"

messages=[
    {"role": "system", "content": "你是一个信息抽取器，只输出 JSON，不要代码块标记，不要解释文字。"},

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
from pydantic import ValidationError

content = resp.choices[0].message.content
try:
    person = Person.model_validate_json(content)
    print(person)
except ValidationError as e:
    print("校验失败:")
    print(e)
    print("原文:", content)