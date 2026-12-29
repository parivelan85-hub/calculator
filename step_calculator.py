# Step-by-Step (BODMAS) Calculator with history and "ans" memory
import ast
import operator

OPS = {
    ast.Add: ("+", operator.add),
    ast.Sub: ("-", operator.sub),
    ast.Mult: ("*", operator.mul),
    ast.Div: ("/", operator.truediv),
}

def show(n):
    text = str(int(n)) if n == int(n) else str(round(n, 4))
    return f"({text})" if n < 0 else text

def solve(node, steps):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -solve(node.operand, steps)
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        a = solve(node.left, steps)
        b = solve(node.right, steps)
        symbol, function = OPS[type(node.op)]
        result = function(a, b)
        steps.append(f"{show(a)} {symbol} {show(b)} = {show(result)}")
        return result
    raise ValueError

history = []
ans = 0
print("=== STEP-BY-STEP CALCULATOR ===")
print("Type a sum, 'ans' for last answer, 'history' or 'exit'")

while True:
    text = input("\n> ").strip().lower()
    if text == "exit":
        print("Goodbye!")
        break
    if text == "history":
        print("\n".join(history) or "No history yet.")
        continue
    try:
        steps = []
        tree = ast.parse(text.replace("ans", f"({ans})"), mode="eval")
        ans = solve(tree.body, steps)
        for number, step in enumerate(steps, 1):
            print(f"Step {number}: {step}")
        print(f"Answer: {show(ans)}")
        history.append(f"{text} = {show(ans)}")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except (SyntaxError, ValueError):
        print("Invalid sum. Example: (5 + 3) * 2")
