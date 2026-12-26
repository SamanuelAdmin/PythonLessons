## Тема: Flask REST API: jsonify, Blueprint 
### Теоретична частина:
- REST API: Flask повертає JSON замість HTML
- HTTP-статус коди: return jsonify(...), 201 request.json — отримати JSON з тіла POST-запиту 
- Blueprint: організація великих Flask-проектів на модулі 
- Тестування API: Thunder Client (розширення VS Code) або curl 

### Практична частина:
- REST API для нотаток: GET /api/notes → список, POST /api/notes → створити, DELETE /api/notes/<id> → видалити 
- Тестуємо через Thunder Client: відправляємо запити і бачимо JSON

---

REST (Representational State Transfer) is an architectural style for designing distributed systems around _resources_ and a _uniform interface_. 
An API that follows REST architectural constraints is known as a RESTful API.

**Key Features of REST APIs:**
- Uses standard HTTP methods for CRUD operations:
- Follows a stateless design (each request is processed independently).
- Uses JSON or XML for structured data exchange.
- Enables easy integration with web, mobile, and third-party services.

This makes REST APIs scalable, flexible, and easy to integrate with different platforms.

``` python3
from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
books = [
    {"id": 1, "title": "Concept of Physics", "author": "H.C Verma"},
    {"id": 2, "title": "Gunahon ka Devta", "author": "Dharamvir Bharti"},
    {"id": 3, "title": "Problems in General Physsics", "author": "I.E Irodov"}
]

# Get all books
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# Get a single book by ID
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = next((book for book in books if book["id"] == book_id), None)
    return jsonify(book) if book else (jsonify({"error": "Book not found"}), 404)

# Add a new book
@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.json
    books.append(new_book)
    return jsonify(new_book), 201

# Update a book
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    book = next((book for book in books if book["id"] == book_id), None)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    data = request.json
    book.update(data)
    return jsonify(book)

# Delete a book
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    global books
    books = [book for book in books if book["id"] != book_id]
    return jsonify({"message": "Book deleted"})

if __name__ == '__main__':
    app.run(debug=True)
```

### How to Use Blueprint in Flask Applications
The main idea behind Blueprints is to organize a Flask application into separate modules, 
each handling a specific feature with its own routes, templates, and static files. 
This helps keep the application structured and reduces complexity.
Additionally, these modules can not only be integrated into the main Flask
app but also reused in other applications if needed.

```
/flask_app
│── /app
│   │── /routes
│   │   │── __init__.py
│   │   │── user_routes.py
│   │── __init__.py
│── run.py
```

- user_routes.py
```python3
from flask import Blueprint

# Create a blueprint instance
user_bp = Blueprint('user', __name__)

@user_bp.route('/users')
def get_users():
    return {"message": "List of users"}
```

- __init__.py
```python3
from flask import Flask
from app.routes.user_routes import user_bp  # Import blueprint

def create_app():
    app = Flask(__name__)
    
    # Register blueprint
    app.register_blueprint(user_bp, url_prefix='/api')
    
    return app
```

- app.py
```
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```


### Testing REST api with CURL
<code>curl -v http://localhost:8082/spring-rest/foos/9</code><br>
<code>curl -d '{"id":9,"name":"baeldung"}' -H 'Content-Type: application/json' 
  http://localhost:8082/spring-rest/foos/new</code><br>
<code>curl -d @request.json -H 'Content-Type: application/json' 
  -X PUT http://localhost:8082/spring-rest/foos/9</code>
