import ast
from flask import Flask, request, jsonify

app = Flask(__name__)


def safe_parse_user_input(raw_value):
    if raw_value is None:
        raise ValueError("Missing input")
    try:
        return ast.literal_eval(raw_value)
    except (ValueError, SyntaxError) as exc:
        raise ValueError("Invalid literal input") from exc


@app.route('/evaluate', methods=['POST'])
def evaluate():
    raw_expression = request.form.get('expression', '')
    try:
        parsed_value = safe_parse_user_input(raw_expression)
        return jsonify({"result": parsed_value})
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == '__main__':
    app.run(debug=False)
