import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

ALLOWED_ACTIONS = {
    "status": ["echo", "status"],
    "health": ["echo", "health"],
    "version": ["echo", "version"],
}


def run_allowed_action(action: str) -> str:
    if action not in ALLOWED_ACTIONS:
        raise ValueError("Unsupported action")

    result = subprocess.run(
        ALLOWED_ACTIONS[action],
        capture_output=True,
        text=True,
        shell=False,
        check=True,
    )
    return result.stdout.strip()


@app.route("/run", methods=["POST"])
def run_command():
    payload = request.get_json(silent=True) or {}
    action = str(payload.get("action", "")).strip().lower()

    if not action:
        return jsonify({"error": "Missing action"}), 400

    try:
        output = run_allowed_action(action)
        return jsonify({"output": output}), 200
    except ValueError:
        return jsonify({"error": "Invalid action"}), 400
    except subprocess.CalledProcessError:
        return jsonify({"error": "Action failed"}), 500


if __name__ == "__main__":
    app.run(debug=False)
