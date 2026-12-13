import json
from flask import Flask, request, jsonify

app = Flask(__name__)


def parse_user_input(raw_data: str):
    """Safely parse structured input as JSON only."""
    if not isinstance(raw_data, str):
        raise ValueError("Input must be a JSON string")

    if len(raw_data) > 10000:
        raise ValueError("Input too large")

    try:
        parsed = json.loads(raw_data)
    except json.JSONDecodeError as exc:
        raise ValueError("Invalid JSON input") from exc

    if not isinstance(parsed, (dict, list)):
        raise ValueError("Parsed JSON must be an object or array")

    return parsed


@app.route('/parse', methods=['POST'])
def parse_endpoint():
    raw_data = request.get_data(as_text=True)
    try:
        parsed = parse_user_input(raw_data)
        return jsonify({"status": "ok", "parsed": parsed}), 200
    except ValueError as exc:
        return jsonify({"status": "error", "message": str(exc)}), 400


if __name__ == '__main__':
    app.run(debug=False)
