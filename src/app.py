import os
from flask import Flask, jsonify

app = Flask(__name__)
ENV = os.getenv("APP_ENV", "dev")
LOG_LEVEL = os.getenv("LOG_LEVEL", "debug")

@app.route("/")
def home():
    return f"Running in {ENV} environment"

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "env": ENV,
        "log_level": LOG_LEVEL
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
