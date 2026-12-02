"""Тестовый стенд для ЛР4: контактная форма с серверной валидацией полей."""
import re  # регулярные выражения для проверки email и телефона

from flask import Flask, render_template, request

app = Flask(__name__)  # создание веб-приложения

TOPICS = ["Вопрос", "Предложение", "Жалоба"]  # допустимые темы обращения
EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")  # шаблон email: имя@домен.зона
PHONE_RE = re.compile(r"^\+?\d{10,15}$")  # шаблон телефона: необязательный + и 10–15 цифр


# Проверка полей формы; возвращает словарь ошибок {поле: текст}
def validate(form):
    errors = {}  # пока ошибок нет
    # Значения полей без пробелов по краям; в телефоне убираем пробелы и дефисы
    name = form.get("name", "").strip()
    email = form.get("email", "").strip()
    phone = form.get("phone", "").strip().replace(" ", "").replace("-", "")
    topic = form.get("topic", "")
    message = form.get("message", "").strip()

    # Имя: обязательно, 2–50 символов
    if not name:
        errors["name"] = "Поле «Имя» обязательно для заполнения"
    elif not 2 <= len(name) <= 50:
        errors["name"] = "Имя должно содержать от 2 до 50 символов"

    # Email: обязателен и должен соответствовать шаблону
    if not email:
        errors["email"] = "Поле «Email» обязательно для заполнения"
    elif not EMAIL_RE.match(email):
        errors["email"] = "Введите корректный email"

    # Телефон: необязательный, но если заполнен — проверяется формат
    if phone and not PHONE_RE.match(phone):
        errors["phone"] = "Телефон должен содержать от 10 до 15 цифр"

    # Тема: должна быть выбрана из списка
    if topic not in TOPICS:
        errors["topic"] = "Выберите тему обращения"

    # Сообщение: обязательно, 10–500 символов
    if not message:
        errors["message"] = "Поле «Сообщение» обязательно для заполнения"
    elif not 10 <= len(message) <= 500:
        errors["message"] = "Сообщение должно содержать от 10 до 500 символов"

    # Согласие: флажок должен быть отмечен
    if form.get("agree") != "on":
        errors["agree"] = "Необходимо согласие на обработку персональных данных"
    return errors


# Страница формы: GET — показать пустую форму, POST — проверить и ответить
@app.route("/", methods=["GET"])
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        errors = validate(request.form)  # проверить отправленные данные
        if not errors:  # ошибок нет — показать сообщение об успешной отправке
            return render_template("contact.html", topics=TOPICS, errors={}, form={},
                                   success=f"Спасибо, {request.form['name'].strip()}! Ваше сообщение отправлено.")
        # есть ошибки — вернуть форму с введёнными данными и текстами ошибок
        return render_template("contact.html", topics=TOPICS, errors=errors, form=request.form, success=None)
    return render_template("contact.html", topics=TOPICS, errors={}, form={}, success=None)  # обычное открытие страницы


if __name__ == "__main__":
    app.run(port=5004)  # ручной запуск стенда на порту 5004
