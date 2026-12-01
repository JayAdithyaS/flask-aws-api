from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Launch AWS EC2 instance", "done": True},
    {"id": 2, "title": "Configure Gunicorn and Nginx", "done": False},
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Flask REST API running on AWS EC2 with Gunicorn & Nginx",
        "status": "healthy"
    }), 200


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify({"tasks": tasks}), 200


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Task title is required"}), 400
    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "done": False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)