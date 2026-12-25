import os
import json

from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

from calculator import calculator, get_time

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

# 告诉模型：有两个工具，分别叫什么、要什么参数
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "计算两个数的加减乘除",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "op": {"type": "string", "enum": ["add", "sub", "mul", "div"]},
                },
                "required": ["a", "b", "op"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "获取当前时间",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

MAX_STEPS = 5


def run_agent(question):
    messages = [{"role": "user", "content": question}]

    for step in range(MAX_STEPS):
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            tools=TOOLS,
        )
        msg = resp.choices[0].message

        # 没有工具调用：模型已经直接回答，结束
        if not msg.tool_calls:
            print("AI:", msg.content)
            return

        # 有工具调用：先把模型这条消息放回历史
        messages.append(msg)

        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)   # 字符串 -> 字典

            if tc.function.name == "calculator":
                result = calculator(args["a"], args["b"], args["op"])
            else:
                result = get_time()

            # 把工具结果放回历史，tool_call_id 要和模型给的 id 对上
            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": result,
            })

    print("超过最大轮数，停止")


if __name__ == "__main__":
    while True:
        q = input("你：")
        if q == "exit":
            break
        run_agent(q)
