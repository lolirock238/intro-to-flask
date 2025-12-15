## Todo API with Flask

This is a very small **Intro to Flask** project that implements a simple Todo API.

### Endpoints

- **GET `/todos`**: Get all todos.
- **GET `/todos/<id>`**: Get a single todo by id.
- **POST `/todos`**: Create a new todo.
- **PUT `/todos/<id>`**: Update an existing todo.
- **DELETE `/todos/<id>`**: Delete a todo.

All data is stored in memory inside the Python process (no database), so it will reset whenever the server restarts.

### Setup

1. **Create & activate a virtual environment** (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # on macOS / Linux
# .\venv\Scripts\activate  # on Windows PowerShell
```

2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

3. **Run the Flask development server**:

```bash
export FLASK_APP=app.py
export FLASK_ENV=development  # optional, enables debug mode
flask run
```

The app will be available at `http://127.0.0.1:5000`.

### Example Requests (using `curl`)

- **Get all todos**

```bash
curl http://127.0.0.1:5000/todos
```

- **Get a specific todo (e.g., id=1)**

```bash
curl http://127.0.0.1:5000/todos/1
```

- **Create a new todo**

```bash
curl -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk", "description": "2L of whole milk", "done": false}'
```

- **Update an existing todo**

```bash
curl -X PUT http://127.0.0.1:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"done": true}'
```

- **Delete a todo**

```bash
curl -X DELETE http://127.0.0.1:5000/todos/1
```


