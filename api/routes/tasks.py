from flask import Blueprint, jsonify, request

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")

_task_store: list[dict] = []


@tasks_bp.route("", methods=["POST"])
def create_task():
    data = request.get_json()
    spider = data.get("spider", "")
    seed_urls = data.get("seed_urls", [])

    task = {
        "id": len(_task_store) + 1,
        "spider": spider,
        "seed_urls": seed_urls,
        "status": "created",
    }
    _task_store.append(task)
    return jsonify({"task": task, "message": "Task created"}), 200


@tasks_bp.route("", methods=["GET"])
def list_tasks():
    return jsonify({"tasks": _task_store})
