from flask import Flask, request, jsonify

app = Flask(__name__)

users = {
    1: {"name": "Rohit", "age": 22}
}

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

@app.route('/users/<int:user_id>', methods=['POST'])
def add_user(user_id):
    users[user_id] = request.json
    return jsonify({"message": "User added"})

@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    users[user_id] = request.json
    return jsonify({"message": "User updated"})

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    del users[user_id]
    return jsonify({"message": "User deleted"})

if __name__ == '__main__':
    app.run(debug=True)