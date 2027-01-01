import ast
import operator

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_eval(expression: str):
    """Safely evaluate basic arithmetic expressions only."""
    node = ast.parse(expression, mode="eval")

    def _eval(current):
        if isinstance(current, ast.Expression):
            return _eval(current.body)
        if isinstance(current, ast.Constant) and isinstance(current.value, (int, float)):
            return current.value
        if isinstance(current, ast.Num):
            return current.n
        if isinstance(current, ast.BinOp) and type(current.op) in _ALLOWED_OPERATORS:
            return _ALLOWED_OPERATORS[type(current.op)](_eval(current.left), _eval(current.right))
        if isinstance(current, ast.UnaryOp) and type(current.op) in _ALLOWED_OPERATORS:
            return _ALLOWED_OPERATORS[type(current.op)](_eval(current.operand))
        raise ValueError("Unsupported expression")

    return _eval(node)


if __name__ == "__main__":
    user_input = input("Enter arithmetic expression: ")
    try:
        result = safe_eval(user_input)
        print(f"Result: {result}")
    except (ValueError, SyntaxError, ZeroDivisionError):
        print("Invalid expression")
