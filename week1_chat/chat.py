import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)
messages=[]
total_tokens=0
def ask(messages):
    global total_tokens #函数内用全局变量得先声明
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages
    ) 
    total_tokens+=resp.usage.total_tokens
    return resp.choices[0].message.content
def ask_stream(messages):
    global total_tokens
    stream = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True,
        stream_options={"include_usage":True}
    )
    full=""
    for chunk in stream:
        if chunk.usage:
            total_tokens+=chunk.usage.total_tokens
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta.content
        if delta:
            full += delta   
            print(delta,end="",flush=True)
    print()
    return full
use_stream=False
while True:
    user_input=input("你：")
    if user_input == "exit":
        print("tokens:",total_tokens)
        break
    messages.append({"role":"user","content":user_input}) #messages是列表，加入的应该是字典，而不是列表
    print("AI：",end="")
    if use_stream:
        reply=ask_stream(messages)
    else:
        reply=ask(messages)
        print(reply)
    messages.append({"role":"assistant","content":reply})