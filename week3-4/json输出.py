import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

text = "张三，20岁，在苏州大学未来校区上学,家住山东，是一名大学生，学习人工智能"
prompt = f"把这段话里的信息抽成 JSON：{text}"

resp = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": prompt}],
)
print(resp.choices[0].message.content)