import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

rooms = {}

@app.route("/")
def index():
    return "Signaling server OK"

@app.route("/offer", methods=["POST"])
def offer():
    data = request.json
    room_id = data.get("room_id")
    offer = data.get("offer")
    rooms.setdefault(room_id, {})["offer"] = offer
    return jsonify({"status": "ok"})

@app.route("/answer", methods=["POST"])
def answer():
    data = request.json
    room_id = data.get("room_id")
    answer = data.get("answer")
    rooms.setdefault(room_id, {})["answer"] = answer
    return jsonify({"status": "ok"})

@app.route("/get-offer/<room_id>")
def get_offer(room_id):
    return jsonify({"offer": rooms.get(room_id, {}).get("offer")})

@app.route("/get-answer/<room_id>")
def get_answer(room_id):
    return jsonify({"answer": rooms.get(room_id, {}).get("answer")})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
