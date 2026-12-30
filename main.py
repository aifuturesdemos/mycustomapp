import shlex
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_COMMANDS = {
    "date": ["date"],
    "uptime": ["uptime"],
    "whoami": ["whoami"],
}


def run_safe_command(command_name: str):
    if command_name not in ALLOWED_COMMANDS:
        return {"error": "invalid command"}, 400

    completed = subprocess.run(
        ALLOWED_COMMANDS[command_name],
        capture_output=True,
        text=True,
        check=False,
    )
    return {
        "command": command_name,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "returncode": completed.returncode,
    }, 200


@app.route("/run", methods=["POST"])
def run_command():
    data = request.get_json(silent=True) or {}
    command_name = str(data.get("command", "")).strip()
    return jsonify(run_safe_command(command_name)[0]), run_safe_command(command_name)[1]


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
