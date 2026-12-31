from flask import Flask, request, jsonify
import subprocess
import re

app = Flask(__name__)

SAFE_PING_TARGET = re.compile(r'^[A-Za-z0-9.-]{1,253}$')


def is_safe_target(value: str) -> bool:
    return bool(SAFE_PING_TARGET.fullmatch(value))


@app.route('/ping', methods=['POST'])
def ping_host():
    data = request.get_json(silent=True) or {}
    host = (data.get('host') or '').strip()

    if not host or not is_safe_target(host):
        return jsonify({'error': 'Invalid host value'}), 400

    try:
        result = subprocess.run(
            ['ping', '-c', '1', host],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
            shell=False,
        )
        return jsonify({
            'stdout': result.stdout,
            'stderr': result.stderr,
            'returncode': result.returncode,
        }), 200
    except subprocess.TimeoutExpired:
        return jsonify({'error': 'Ping request timed out'}), 504


if __name__ == '__main__':
    app.run(debug=False)
