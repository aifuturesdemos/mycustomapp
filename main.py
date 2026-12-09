import ast
from flask import Flask, request, jsonify

app = Flask(__name__)


def safe_parse_expression(user_input):
    """Safely parse only Python literal structures."""
    try:
        return ast.literal_eval(user_input)
    except (ValueError, SyntaxError):
        raise ValueError("Invalid input: only literal data structures are allowed")


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json(silent=True) or {}
    expression = data.get('expression', '')

    if not isinstance(expression, str) or not expression.strip():
        return jsonify({'error': 'A non-empty expression string is required'}), 400

    try:
        result = safe_parse_expression(expression)
        return jsonify({'result': result})
    except ValueError as exc:
        return jsonify({'error': str(exc)}), 400


if __name__ == '__main__':
    app.run(debug=False)
