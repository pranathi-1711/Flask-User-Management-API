
from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user storage
users = {
    1: {"id": 1, "name": "Pranathi", "email": "pranathi@example.com"},
    2: {"id": 2, "name": "Rahul", "email": "rahul@example.com"}
}

# GET - Display all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values())), 200


# GET - Display a particular user
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# POST - Add a new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and email are required"}), 400

    new_id = max(users.keys(), default=0) + 1

    new_user = {
        "id": new_id,
        "name": data["name"],
        "email": data["email"]
    }

    users[new_id] = new_user

    return jsonify(new_user), 201


# PUT - Update an existing user
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True)

    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Name and email are required"}), 400

    users[user_id]["name"] = data["name"]
    users[user_id]["email"] = data["email"]

    return jsonify(users[user_id]), 200


# DELETE - Remove a user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    deleted_user = users.pop(user_id)

    return jsonify({
        "message": "User deleted successfully",
        "user": deleted_user
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
