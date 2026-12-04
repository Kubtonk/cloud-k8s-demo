from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(service="cloud-demo", status="running", version="v1.0.0")


@app.get("/health")
def health():
    return jsonify(status="ok"), 200


@app.get("/version")
def version():
    return jsonify(version="v1.0.0", service="cloud-demo"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
