import os
from flask import Flask

app = Flask(__name__)

secret_key = os.environ.get("SECRET_KEY")
if not secret_key:
    raise RuntimeError("SECRET_KEY environment variable must be set")

app.config["SECRET_KEY"] = secret_key


@app.route("/")
def home():
    return "Application is running securely"


if __name__ == "__main__":
    app.run()
