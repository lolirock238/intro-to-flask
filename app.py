from flask import Flask, jsonify, request, abort

"""
Simple Todo API using Flask.

This file demonstrates the basics of building a RESTful API with Flask.
We keep the data in memory (a Python list) to keep things simple.

Available endpoints:
    GET    /todos         - Get all todos
    GET    /todos/<id>    - Get a single todo by id
    POST   /todos         - Create a new todo
    PUT    /todos/<id>    - Update an existing todo
    DELETE /todos/<id>    - Delete a todo

Run the app:
    export FLASK_APP=app.py
    flask run --debug
"""

app = Flask(__name__)

# In-memory "database" of todos.
# Each todo is a dictionary with the following keys:
#   id (int), title (str), description (str), done (bool)
todos = [
    {
        "id": 1,
        "title": "Learn Flask",
        "description": "Read the Flask documentation and build a simple API.",
        "done": False,
    },
    {
        "id": 2,
        "title": "Build a Todo API",
        "description": "Create CRUD endpoints for managing todos.",
        "done": False,
    },
]


def get_todo_or_404(todo_id: int) -> dict:
    """
    Helper function to find a todo by its ID.
    If the todo does not exist, abort with a 404 error.
    """
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    # abort() immediately stops the request and returns the given HTTP status code
    abort(404, description=f"Todo with id {todo_id} not found")


@app.route("/todos", methods=["GET"])
def get_todos():
    """
    GET /todos
    Return a JSON list of all todos.
    """
    return jsonify(todos), 200


@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    """
    GET /todos/<id>
    Return a single todo by its ID.
    If the todo does not exist, return 404.
    """
    todo = get_todo_or_404(todo_id)
    return jsonify(todo), 200


@app.route("/todos", methods=["POST"])
def create_todo():
    """
    POST /todos
    Create a new todo.

    Expected JSON body example:
        {
            "title": "Buy milk",
            "description": "Get 2L of milk",
            "done": false      # optional, defaults to False
        }
    """
    if not request.is_json:
        abort(400, description="Request body must be JSON")

    data = request.get_json()

    # Basic validation: "title" is required
    title = data.get("title")
    if not title:
        abort(400, description='"title" is required')

    description = data.get("description", "")
    done = bool(data.get("done", False))

    # Generate a new ID.
    # If there are no todos yet, start at 1; otherwise, max(existing_ids) + 1
    new_id = max([todo["id"] for todo in todos], default=0) + 1

    new_todo = {
        "id": new_id,
        "title": title,
        "description": description,
        "done": done,
    }
    todos.append(new_todo)

    # 201 Created is the typical status code for successful POST creation
    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    """
    PUT /todos/<id>
    Update an existing todo.

    Expected JSON body example (all fields optional):
        {
            "title": "New title",
            "description": "New description",
            "done": true
        }
    """
    todo = get_todo_or_404(todo_id)

    if not request.is_json:
        abort(400, description="Request body must be JSON")

    data = request.get_json()

    # Update only fields that are present in the request body
    if "title" in data:
        todo["title"] = data["title"]
    if "description" in data:
        todo["description"] = data["description"]
    if "done" in data:
        todo["done"] = bool(data["done"])

    return jsonify(todo), 200


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    """
    DELETE /todos/<id>
    Delete an existing todo.
    Returns 204 No Content on success.
    """
    todo = get_todo_or_404(todo_id)

    # Remove the todo from the in-memory list
    todos.remove(todo)

    # 204 No Content indicates the resource was successfully deleted
    return "", 204


if __name__ == "__main__":
    # When running `python app.py`, this block will start the development server.
    # In production you would use a proper WSGI server (e.g., gunicorn or uWSGI).
    app.run(debug=True)


