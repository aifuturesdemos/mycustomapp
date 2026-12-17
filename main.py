import shlex
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_COMMANDS = {
    "date": ["date"],
    "uptime": ["uptime"],
    "whoami": ["whoami"],
}


def run_allowed_command(command_name: str):
    if command_name not in ALLOWED_COMMANDS:
        return None, "Command not allowed"

    command = ALLOWED_COMMANDS[command_name]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    return completed.stdout.strip(), None


@app.route('/run', methods=['POST'])
def run_command():
    data = request.get_json(silent=True) or {}
    command_name = data.get('command', '')

    if not isinstance(command_name, str) or not command_name:
        return jsonify({"error": "A valid command is required"}), 400

    command_name = shlex.quote(command_name).strip("'")
    output, error = run_allowed_command(command_name)
    if error:
        return jsonify({"error": error}), 400

    return jsonify({"output": output})


if __name__ == '__main__':
    app.run(debug=False)
