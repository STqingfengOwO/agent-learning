import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

from pydantic import BaseModel, ValidationError

# 定义期望的 JSON 结构：字段名、类型都由这个类约束
class Person(BaseModel):
    name: str
    age: int
    school: str
    city: str
    hometown: str
    occupation: str
    major: str

text = "张三，20岁，在苏州大学未来校区上学,苏州，家住山东，是一名大学生，学习人工智能"
prompt = f"把这段话里的信息抽成 JSON：{text}"

messages=[
    # system：定角色 + 明确限制字段名，减少模型自由发挥
    {"role": "system", "content": "你是一个信息抽取器，只输出 JSON，不要代码块标记，不要解释文字。JSON 必须且只能包含这些键：name, age, school, city, hometown, job, major。"},

    # few-shot：用示例固定字段名和格式
    {"role": "user", "content": "李四，30岁，上海，产品经理"},
    {"role": "assistant", "content": '{"name":"李四","age":30,"city":"上海","job":"产品经理"}'},
    {"role": "user", "content": "王五，25岁，杭州，前端工程师"},
    {"role": "assistant", "content": '{"name":"王五","age":25,"city":"杭州","job":"前端工程师"}'},

    # 真正要抽取的内容
    {"role": "user", "content": prompt},
]

# 最多重试 2 次（总共最多调用 3 次），防止模型一直出错时无限烧钱
MAX_RETRIES = 2
person = None

for attempt in range(MAX_RETRIES + 1):
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        response_format={"type": "json_object"},  # 内置 JSON 模式：保证返回合法 JSON
    )
    content = resp.choices[0].message.content
    print(f"[第 {attempt + 1} 次返回] {content}")

    try:
        # 校验 + 解析一步完成；字段缺失/类型不对会抛 ValidationError
        person = Person.model_validate_json(content)
        print(f"第 {attempt + 1} 次尝试成功:", person)
        break
    except ValidationError as e:
        print(f"第 {attempt + 1} 次尝试失败:\n{e}")
        if attempt < MAX_RETRIES:
            # 先把模型这次的坏输出放回历史，让它知道自己上次输出了什么
            messages.append({"role": "assistant", "content": content})
            # 再把校验错误的原文发给它，要求重试
            messages.append({
                "role": "user",
                "content": f"你上次的输出不合法，错误信息：{e}\n请只输出符合要求的 JSON。",
            })
        else:
            print("重试次数用尽，放弃")

# 最终结果
if person is not None:
    print("最终抽取结果:", person.model_dump())
else:
    print("最终失败，未能得到合法的 Person 对象")
