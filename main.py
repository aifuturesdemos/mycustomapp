import os
from flask import Flask, jsonify

app = Flask(__name__)

secret_key = os.environ.get("APP_SECRET_KEY")
if not secret_key:
    raise RuntimeError("APP_SECRET_KEY environment variable must be set")
app.config["SECRET_KEY"] = secret_key


@app.route("/")
def home():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run()
