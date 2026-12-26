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

