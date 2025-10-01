from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/time", methods=["GET"])
def get_time():
    now_utc = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    now_local = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return jsonify({
        "utc": now_utc,
        "local": now_local,
        "server": "flask-warmup"
    })

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"message": "API is alive"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=40271)
