import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

rooms = {}  # { room_id: {"offer": ..., "answer": ...} }

@app.route("/")
def index():
    return "Signaling server OK"

@app.route("/offer", methods=["POST"])
def offer():
    data = request.json
    room_id = data.get("room_id")
    offer = data.get("offer")
    if not room_id or not offer:
        return jsonify({"error": "missing room_id or offer"}), 400
    rooms.setdefault(room_id, {})["offer"] = offer
    return jsonify({"status": "ok"})

@app.route("/answer", methods=["POST"])
def answer():
    data = request.json
    room_id = data.get("room_id")
    answer = data.get("answer")
    if not room_id or not answer:
        return jsonify({"error": "missing room_id or answer"}), 400
    rooms.setdefault(room_id, {})["answer"] = answer
    return jsonify({"status": "ok"})

@app.route("/get-offer/<room_id>", methods=["GET"])
def get_offer(room_id):
    room = rooms.get(room_id, {})
    return jsonify({"offer": room.get("offer")})

@app.route("/get-answer/<room_id>", methods=["GET"])
def get_answer(room_id):
    room = rooms.get(room_id, {})
    return jsonify({"answer": room.get("answer")})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
