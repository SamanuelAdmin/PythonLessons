Тема: Flask: сесії та автентифікація 

Теоретична частина:
- Сесія (session): як Flask пам'ятає «хто зайшов» app.secret_key — обов'язково для сесій session['key'] = value, session.get('key'), session.pop('key') 
- Простий логін: перевіряємо ім'я/пароль → session['user'] = name 
- Захист маршрутів: if 'user' not in session: redirect('/login') 
- Logout: session.clear() 

Практична частина:
Система логін/логаут: /login (POST → session), /logout (clear), /profile (захищений маршрут) 
Якщо не залогінений → redirect на /login з flash 'Будь ласка, увійдіть' 

Завдання:
На 3–4 бали:
Список «адмін-зони»: якщо session['role'] == 'admin' → показати таблицю всіх юзерів 
На 5 балів:
Реєстрація + логін: зберігати юзерів у SQLite з хешованим паролем (hashlib.sha256) 


### Code example
```python
from flask import Flask, render_template, redirect, request, session
from flask_session import Session

app = Flask(__name__)

                    # Configuration 
app.config["SESSION_PERMANENT"] = False     # Sessions expire when the browser is closed
app.config["SESSION_TYPE"] = "filesystem"     # Store session data in files

# Initialize Flask-Session
Session(app)

@app.route("/")
def index():
    # If no username in session, redirect to login
    if not session.get("name"):
        return redirect("/login")
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Record the user name in session
        session["name"] = request.form.get("name")
        return redirect("/")
    return render_template("login.html")

@app.route("/logout")
def logout():
    # Clear the username from session
    session["name"] = None
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
```
