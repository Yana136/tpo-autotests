"""Тестовый стенд для ЛР3: страница логина и личный кабинет с кнопкой Logout."""
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)              # создание веб-приложения
app.secret_key = "tpo-lab3-secret"  # ключ для подписи сессии (хранит вошедшего пользователя)

# тестовые учётные записи: логин -> пароль
USERS = {"student": "Test123!", "teacher": "Qwerty2026"}


# Главная страница перенаправляет на страницу логина
@app.route("/")
def index():
    return redirect(url_for("login"))


# Страница логина: GET — показать форму, POST — проверить логин и пароль
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()   # логин из формы
        password = request.form.get("password", "")           # пароль из формы
        if not username or not password:
            error = "Введите логин и пароль"                  # пустые поля
        elif USERS.get(username) != password:
            error = "Неверный логин или пароль"               # неверные данные
        else:
            session["user"] = username                         # запомнить пользователя
            return redirect(url_for("dashboard"))              # перейти в личный кабинет
    return render_template("login.html", error=error)          # показать форму (с ошибкой, если есть)


# Личный кабинет: доступен только после входа
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))                      # не вошёл — обратно на логин
    return render_template("dashboard.html", user=session["user"])


# Выход: очистить сессию и вернуться на страницу логина
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# Запуск стенда вручную: python -m login_app.app
if __name__ == "__main__":
    app.run(port=5003, debug=False)
