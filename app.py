from flask import Flask, request, jsonify
import sqlite3, os

app = Flask(__name__)

def db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = db()
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT)")
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return jsonify({"message": "REST API is running", "endpoints": ["/users"]})

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    conn = db()
    cur = conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (data["name"], data["email"]))
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return jsonify({"id": user_id, "name": data["name"], "email": data["email"]}), 201

@app.route("/users", methods=["GET"])
def get_users():
    conn = db()
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return jsonify([dict(u) for u in users])

@app.route("/users/<int:id>", methods=["PUT"])
def update_user(id):
    data = request.get_json()
    conn = db()
    conn.execute("UPDATE users SET name=?, email=? WHERE id=?", (data["name"], data["email"], id))
    conn.commit()
    conn.close()
    return jsonify({"message": "User updated"})

@app.route("/users/<int:id>", methods=["DELETE"])
def delete_user(id):
    conn = db()
    conn.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "User deleted"})

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))