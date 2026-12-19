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


