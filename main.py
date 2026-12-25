import re
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_COMMANDS = {
    "date": ["date"],
    "uptime": ["uptime"],
    "whoami": ["whoami"],
}

SAFE_INPUT_PATTERN = re.compile(r"^[a-zA-Z0-9_-]+$")


def run_safe_command(command_name: str):
    if not command_name or not SAFE_INPUT_PATTERN.fullmatch(command_name):
        return {"error": "invalid command"}, 400

    if command_name not in ALLOWED_COMMANDS:
        return {"error": "command not allowed"}, 403

    completed = subprocess.run(
        ALLOWED_COMMANDS[command_name],
        capture_output=True,
        text=True,
        shell=False,
        check=False,
        timeout=5,
    )
    return {
        "command": command_name,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "returncode": completed.returncode,
    }, 200


@app.route("/run", methods=["POST"])
def run_command():
    payload = request.get_json(silent=True) or {}
    command_name = payload.get("command", "")
    body, status = run_safe_command(command_name)
    return jsonify(body), status


@app.route("/")
def index():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
