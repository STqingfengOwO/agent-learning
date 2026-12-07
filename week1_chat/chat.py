import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
messages=[]
def ask(messages):
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    )
    return resp.choices[0].message.content
while True:
    user_input=input("你：")
    if user_input == "exit":
        break
    messages.append({"role":"user","content":user_input}) #messages是列表，加入的应该是字典，而不是列表
    reply=ask(messages)
    #messages.append({"role":"assistant","content":reply})
    print("AI：",reply)
