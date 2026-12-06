import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
def ask(messages):
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    )
    return resp.choices[0].message.content
print(ask([{"role":"user","content":"你好"}]))