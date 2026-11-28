import re
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

SAFE_NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+$")


def validate_hostname(value: str) -> str:
    if not value or not SAFE_NAME_PATTERN.fullmatch(value):
        raise ValueError("Invalid host value")
    return value


@app.route("/ping", methods=["POST"])
def ping_host():
    data = request.get_json(silent=True) or {}
    host = validate_hostname(str(data.get("host", "")).strip())

    result = subprocess.run(
        ["ping", "-c", "1", host],
        capture_output=True,
        text=True,
        check=False,
        shell=False,
        timeout=5,
    )

    return jsonify(
        {
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    )


@app.errorhandler(ValueError)
def handle_value_error(err):
    return jsonify({"error": str(err)}), 400


if __name__ == "__main__":
    app.run()
