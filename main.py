import ast
import json
from flask import Flask, request, jsonify

app = Flask(__name__)


def safe_parse_input(raw_value):
    """Safely parse simple literal input without executing code."""
    if raw_value is None:
        raise ValueError("Missing input")

    if isinstance(raw_value, (dict, list, int, float, bool)):
        return raw_value

    if not isinstance(raw_value, str):
        raise ValueError("Unsupported input type")

    raw_value = raw_value.strip()
    if not raw_value:
        raise ValueError("Empty input")

    try:
        return json.loads(raw_value)
    except Exception:
        pass

    try:
        return ast.literal_eval(raw_value)
    except (ValueError, SyntaxError):
        raise ValueError("Invalid input format")


@app.route('/parse', methods=['POST'])
def parse_input():
    payload = request.get_json(silent=True) or {}
    raw_value = payload.get('input')

    try:
        parsed = safe_parse_input(raw_value)
        return jsonify({"parsed": parsed}), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == '__main__':
    app.run(debug=False)
