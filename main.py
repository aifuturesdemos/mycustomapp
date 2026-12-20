import ast
import html
from flask import Flask, request, jsonify

app = Flask(__name__)


def safe_parse_user_input(raw_value: str):
    """Safely parse simple Python literal structures only."""
    if raw_value is None:
        raise ValueError("Missing input")
    if len(raw_value) > 1000:
        raise ValueError("Input too large")
    try:
        return ast.literal_eval(raw_value)
    except (ValueError, SyntaxError) as exc:
        raise ValueError("Invalid input format") from exc


@app.route("/parse", methods=["POST"])
def parse_input():
    payload = request.get_json(silent=True) or {}
    raw_value = payload.get("data", "")
    try:
        parsed = safe_parse_user_input(raw_value)
        return jsonify({"parsed": parsed})
    except ValueError as exc:
        return jsonify({"error": html.escape(str(exc))}), 400


@app.route("/")
def index():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
