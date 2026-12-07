import ast


def safe_eval(expression: str):
    """Safely evaluate basic Python literals only."""
    return ast.literal_eval(expression)


if __name__ == "__main__":
    user_input = input("Enter a Python literal: ")
    try:
        result = safe_eval(user_input)
        print(result)
    except (ValueError, SyntaxError):
        print("Invalid input")
