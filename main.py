import json
from flask import Flask, request, jsonify

app = Flask(__name__)


def parse_user_input(raw_data: str):
    """Safely parse user-controlled input as JSON."""
    if not raw_data:
        return {}
    return json.loads(raw_data)


@app.route('/parse', methods=['POST'])
def parse_route():
    raw_data = request.data.decode('utf-8')
    try:
        parsed = parse_user_input(raw_data)
        return jsonify(parsed), 200
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON input"}), 400


if __name__ == '__main__':
    app.run()
