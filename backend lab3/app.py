from flask import Flask, jsonify

app = Flask(__name__)


tasks = [
    {"id": 1, "title": "Сделать лабораторную", "done": False},
    {"id": 2, "title": "Написать отчёт", "done": True},
    {"id": 3, "title": "Подготовиться к экзамену", "done": False},
]

comments = [
    {"id": 1, "taskId": 1, "text": "Начал работу"},
    {"id": 2, "taskId": 1, "text": "Осталось 2 пункта"},
    {"id": 3, "taskId": 2, "text": "Отправлен преподавателю"},
]

projects = [
    {"projectId": "alpha", "taskIds": [1, 3]},
    {"projectId": "beta", "taskIds": [2]},
]


@app.route("/items")
def get_items():
    return jsonify(tasks)


@app.route("/items/<string:item_id>")
def get_item(item_id):
    if not item_id.isdigit():
        return jsonify({
            "error": "Bad Request",
            "message": f"id должен быть числом, получено: '{item_id}'"
        }), 400

    task_id = int(item_id)
    task = next((t for t in tasks if t["id"] == task_id), None)

    if not task:
        return jsonify({
            "error": "Not Found",
            "message": f"Задача с id={task_id} не найдена"
        }), 404

    return jsonify(task)


@app.route("/items/<string:item_id>/<string:related>")
def get_item_related(item_id, related):
    if not item_id.isdigit():
        return jsonify({
            "error": "Bad Request",
            "message": f"id должен быть числом, получено: '{item_id}'"
        }), 400

    task_id = int(item_id)
    task = next((t for t in tasks if t["id"] == task_id), None)

    if not task:
        return jsonify({
            "error": "Not Found",
            "message": f"Задача с id={task_id} не найдена"
        }), 404

    if related != "comments":
        return jsonify({
            "error": "Not Found",
            "message": f"Вложенный ресурс '{related}' не поддерживается"
        }), 404

    result = [c for c in comments if c["taskId"] == task_id]
    return jsonify(result)


@app.route("/<string:category>/items")
def get_category_items(category):
    project = next(
        (p for p in projects if p["projectId"].lower() == category.lower()),
        None
    )

    if not project:
        return jsonify({
            "error": "Not Found",
            "message": f"Категория '{category}' не найдена"
        }), 404

    result = [t for t in tasks if t["id"] in project["taskIds"]]
    return jsonify(result)


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not Found", "message": "Маршрут не найден"}), 404


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)