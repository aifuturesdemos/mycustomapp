import re
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

SAFE_COMMANDS = {
    "date": ["date"],
    "uptime": ["uptime"],
    "whoami": ["whoami"],
}

SAFE_ARG_PATTERN = re.compile(r"^[a-zA-Z0-9._-]{1,64}$")


def run_safe_command(command_name: str, user_arg: str | None = None) -> str:
    if command_name not in SAFE_COMMANDS:
        raise ValueError("Unsupported command")

    cmd = list(SAFE_COMMANDS[command_name])

    if user_arg:
        if not SAFE_ARG_PATTERN.fullmatch(user_arg):
            raise ValueError("Invalid argument")
        cmd.append(user_arg)

    completed = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=False)
    return completed.stdout.strip()


@app.route("/run", methods=["POST"])
def run_command():
    data = request.get_json(silent=True) or {}
    command_name = data.get("command", "")
    user_arg = data.get("arg")

    try:
        output = run_safe_command(command_name, user_arg)
        return jsonify({"status": "ok", "output": output})
    except ValueError as exc:
        return jsonify({"status": "error", "message": str(exc)}), 400
    except subprocess.CalledProcessError:
        return jsonify({"status": "error", "message": "Command execution failed"}), 500


if __name__ == "__main__":
    app.run(debug=False)
