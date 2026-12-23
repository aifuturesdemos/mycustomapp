import ast


def safe_calculate(expression: str):
    """Safely evaluate basic arithmetic expressions only."""
    allowed_nodes = {
        ast.Expression,
        ast.BinOp,
        ast.UnaryOp,
        ast.Constant,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.Mod,
        ast.Pow,
        ast.USub,
        ast.UAdd,
        ast.Load,
    }

    tree = ast.parse(expression, mode="eval")
    for node in ast.walk(tree):
        if type(node) not in allowed_nodes:
            raise ValueError("Unsupported expression")

    return eval(compile(tree, "<string>", "eval"), {"__builtins__": {}}, {})


if __name__ == "__main__":
    user_input = input("Enter arithmetic expression: ")
    try:
        result = safe_calculate(user_input)
        print(f"Result: {result}")
    except Exception:
        print("Invalid expression")
