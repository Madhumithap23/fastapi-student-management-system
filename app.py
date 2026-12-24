
from flask import Flask, jsonify

app = Flask(__name__)

rooms = [
    {"room_id": 101, "type": "Single", "price": 1500, "available": True},
    {"room_id": 102, "type": "Double", "price": 2500, "available": True},
    {"room_id": 103, "type": "Deluxe", "price": 3500, "available": False},
    {"room_id": 104, "type": "Single", "price": 1800, "available": True},
    {"room_id": 105, "type": "Suite", "price": 5000, "available": True}
]

# 1. Welcome API
@app.route('/')
def home():
    return jsonify({"message": "Welcome to Hotel Management API"})

# 2. Display room by ID
@app.route('/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    for room in rooms:
        if room["room_id"] == room_id:
            return jsonify(room)
    return jsonify({"message": "Room not found"}), 404

# 3. Display all available rooms
@app.route('/available', methods=['GET'])
def available_rooms():
    result = []
    for room in rooms:
        if room["available"] == True:
            result.append(room)
    return jsonify(result)

# 4. Display total room count
@app.route('/count', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})

# 5. Display rooms costing more than 2000
@app.route('/expensive', methods=['GET'])
def expensive_rooms():
    result = []
    for room in rooms:
        if room["price"] > 2000:
            result.append(room)
    return jsonify(result)

# 6. Display all single rooms
@app.route('/single', methods=['GET'])
def single_rooms():
    result = []
    for room in rooms:
        if room["type"].lower() == "single":
            result.append(room)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
