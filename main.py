import re
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

SAFE_NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+$")


def validate_target(value: str) -> str:
    if not value or not SAFE_NAME_PATTERN.fullmatch(value):
        raise ValueError("Invalid target value")
    return value


@app.route("/run", methods=["POST"])
def run_command():
    data = request.get_json(silent=True) or {}
    target = validate_target(str(data.get("target", "")).strip())

    result = subprocess.run(
        ["echo", target],
        capture_output=True,
        text=True,
        check=False,
        shell=False,
    )

    return jsonify({
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode,
    })


@app.errorhandler(ValueError)
def handle_value_error(error):
    return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
