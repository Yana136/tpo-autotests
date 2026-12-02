"""ЛР5: те же проверки, что и в коллекции Postman, на Python (requests + pytest)."""
import re  # регулярное выражение для проверки формата email

import pytest
import requests  # HTTP-запросы к API

BASE_URL = "https://jsonplaceholder.typicode.com"  # адрес тестируемого API (как переменная baseUrl в Postman)
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")  # простая проверка формата email


# Фикстура: одна HTTP-сессия на все тесты файла с заголовком JSON
@pytest.fixture(scope="module")
def session():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json; charset=UTF-8"})
    yield s  # передать сессию тестам
    s.close()  # закрыть после всех тестов


# GET /users/1 — те же проверки, что в Postman: статус, время, тип, структура JSON, значения
def test_get_user(session):
    r = session.get(f"{BASE_URL}/users/1", timeout=10)  # отправить GET-запрос
    assert r.status_code == 200  # статус 200 OK
    assert r.elapsed.total_seconds() < 2  # ответ быстрее 2 секунд
    assert "application/json" in r.headers["Content-Type"]  # ответ в формате JSON
    user = r.json()  # разобрать JSON-ответ
    # Набор полей пользователя совпадает с ожидаемым
    assert set(user) == {"id", "name", "username", "email", "address", "phone", "website", "company"}
    assert {"street", "city", "zipcode", "geo"} <= set(user["address"])  # в адресе есть нужные поля
    # Значения полей
    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"
    assert user["username"] == "Bret"
    assert EMAIL_RE.match(user["email"])


# POST /users — создание пользователя
def test_create_user(session):
    payload = {"name": "Yana Kuleshova", "username": "yana_k", "email": "yana.kuleshova@example.com"}  # тело запроса
    r = session.post(f"{BASE_URL}/users", json=payload, timeout=10)  # отправить POST с JSON-телом
    assert r.status_code == 201  # 201 Created
    body = r.json()
    assert isinstance(body["id"], int)  # сервер выдал числовой id
    for key, value in payload.items():  # в ответе те же данные, что отправили
        assert body[key] == value


# PUT /users/1 — обновление пользователя
def test_update_user(session):
    payload = {"id": 1, "name": "Leanne Graham", "username": "Bret",
               "email": "leanne.updated@example.com", "phone": "+7-999-123-45-67"}
    r = session.put(f"{BASE_URL}/users/1", json=payload, timeout=10)  # отправить PUT
    assert r.status_code == 200
    body = r.json()
    assert {"id", "name", "username", "email", "phone"} <= set(body)  # структура ответа
    assert body["id"] == 1
    assert body["email"] == "leanne.updated@example.com"  # поля обновились
    assert body["phone"] == "+7-999-123-45-67"


# Негативный тест: несуществующий пользователь, запускается для двух id
@pytest.mark.parametrize("user_id", [9999, 0])
def test_get_missing_user_returns_404(session, user_id):
    r = session.get(f"{BASE_URL}/users/{user_id}", timeout=10)
    assert r.status_code == 404  # 404 Not Found
    assert r.json() == {}  # тело — пустой объект
