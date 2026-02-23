from flask import request, Flask
from shared.redis_client import r
import json

app = Flask(__name__)

@app.route("/api/receipt", methods=["POST"])
def api_receipt():
    data = request.get_json()

    products = data["products"]

    r.hset("receipt", data["receipt_id"], json.dumps(products))

    return {"status": "ok"}

if __name__ == "__main__":
    print("Receipt service starting on port 5000 …")
    app.run(host="0.0.0.0", port=5000)