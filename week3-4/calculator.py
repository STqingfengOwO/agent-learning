from datetime import datetime


def calculator(a: float, b: float, op: str) -> str:
    """按 op 执行四则运算，返回字符串结果。"""
    if op == "add":
        return str(a + b)
    elif op == "sub":
        return str(a - b)
    elif op == "mul":
        return str(a * b)
    elif op == "div":
        if b == 0:
            return "错误：除数不能为 0"
        return str(a / b)
    else:
        return f"不支持的运算: {op}"


def get_time() -> str:
    """返回当前日期时间。"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
