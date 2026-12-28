import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_ACTIONS = {
    "status": ["echo", "status"],
    "health": ["echo", "healthy"],
    "version": ["echo", "1.0.0"],
}


@app.route("/run", methods=["GET"])
def run_command():
    action = request.args.get("action", "").strip().lower()

    if action not in ALLOWED_ACTIONS:
        return jsonify({"error": "invalid action"}), 400

    result = subprocess.run(
        ALLOWED_ACTIONS[action],
        capture_output=True,
        text=True,
        shell=False,
        check=False,
    )

    return jsonify(
        {
            "action": action,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "returncode": result.returncode,
        }
    )


if __name__ == "__main__":
    app.run(debug=False)
