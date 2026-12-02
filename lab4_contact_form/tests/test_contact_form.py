"""ЛР4: позитивный и негативные UI-сценарии контактной формы (Page Object)."""
import pytest

from pages.contact_page import ContactPage  # Page Object страницы формы

# Набор валидных данных; в негативных тестах меняется одно поле
VALID = dict(name="Яна Кулешова", email="yana.kuleshova@example.com", phone="+79991234567",
             topic="Вопрос", message="Здравствуйте! Подскажите сроки сдачи лабораторных работ.", agree=True)


# Позитивный тест (правило R1): все поля валидны -> сообщение об успехе, ошибок нет
def test_positive_all_fields_valid(driver, base_url, shots):
    page = ContactPage(driver, base_url).open()  # открыть форму
    page.fill_form(**VALID).submit()  # заполнить валидными данными и отправить
    assert page.success_message() == "Спасибо, Яна Кулешова! Ваше сообщение отправлено."
    assert page.errors_count() == 0
    page.screenshot(shots / "positive_success.png")


# Негативный тест (правило R2): пустое обязательное поле «Имя» -> текст ошибки
def test_negative_empty_required_name(driver, base_url, shots):
    page = ContactPage(driver, base_url).open()
    page.fill_form(**{**VALID, "name": ""}).submit()  # все поля валидны, кроме имени
    assert page.error_for("name") == "Поле «Имя» обязательно для заполнения"
    assert not page.is_present(ContactPage.SUCCESS)  # сообщения об успехе нет
    page.screenshot(shots / "negative_empty_name.png")


# Правила R2–R7 из таблицы принятия решений: одно невалидное условие при остальных валидных
@pytest.mark.parametrize("field, value, expected_error", [
    ("email", "", "Поле «Email» обязательно для заполнения"),
    ("email", "yana@", "Введите корректный email"),
    ("phone", "12345", "Телефон должен содержать от 10 до 15 цифр"),
    ("topic", "", "Выберите тему обращения"),
    ("message", "", "Поле «Сообщение» обязательно для заполнения"),
    ("message", "Коротко", "Сообщение должно содержать от 10 до 500 символов"),
    ("agree", False, "Необходимо согласие на обработку персональных данных"),
], ids=["email-empty", "email-invalid", "phone-short", "topic-not-selected", "message-empty", "message-short",
        "agree-unchecked"])
# Один тест запускается 7 раз — по разу для каждой строки параметров
def test_negative_single_invalid_field(driver, base_url, field, value, expected_error):
    page = ContactPage(driver, base_url).open()
    page.fill_form(**{**VALID, field: value}).submit()  # испортить одно поле, остальные оставить валидными
    assert page.error_for(field) == expected_error
    assert page.errors_count() == 1  # ошибка ровно одна — у испорченного поля
    assert not page.is_present(ContactPage.SUCCESS)


# Правило R8: отправка пустой формы -> ошибки у всех обязательных полей
def test_negative_all_empty_shows_all_required_errors(driver, base_url, shots):
    page = ContactPage(driver, base_url).open()
    page.submit()  # отправить, ничего не заполняя
    assert page.errors_count() == 5      # имя, email, тема, сообщение, согласие (телефон необязателен)
    page.screenshot(shots / "negative_all_empty.png")
