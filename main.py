import json
from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/deserialize', methods=['POST'])
def deserialize_payload():
    raw_data = request.get_data(as_text=True)

    try:
        payload = json.loads(raw_data)
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON payload'}), 400

    if not isinstance(payload, dict):
        return jsonify({'error': 'Payload must be a JSON object'}), 400

    return jsonify({'status': 'success', 'data': payload}), 200


if __name__ == '__main__':
    app.run(debug=False)
