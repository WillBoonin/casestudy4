from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/time")
def get_time():
    now_utc = datetime.now(timezone.utc)
    now_local = datetime.now()
    payload = {
        "utc_iso": now_utc.isoformat(),
        "local_iso": now_local.isoformat(),
    }
    return jsonify(payload), 200


if __name__ == "__main__":
    # 0.0.0.0 lets it be reachable from other machines on the network
    app.run(host="0.0.0.0", port=8000, debug=True)