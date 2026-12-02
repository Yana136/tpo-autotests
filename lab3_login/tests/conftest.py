import pathlib
import sys

import pytest

LAB = pathlib.Path(__file__).resolve().parent.parent   # папка lab3_login
sys.path.insert(0, str(LAB))                           # чтобы импортировать стенд и driver_factory
from login_app.app import app                           # Flask-приложение (стенд)
from driver_factory import ServerThread, create_chrome  # запуск стенда и браузера

PORT = 5003                     # порт стенда
SHOTS = LAB / "screenshots"     # папка для скриншотов
SHOTS.mkdir(exist_ok=True)


# Фикстура: запуск стенда один раз на весь прогон тестов
@pytest.fixture(scope="session")
def base_url():
    server = ServerThread(app, PORT)
    server.start()                       # до yield — подготовка: запустить сервер
    yield f"http://127.0.0.1:{PORT}"     # передать тестам адрес стенда
    server.stop()                        # после yield — уборка: остановить сервер


# Фикстура: новый браузер для каждого теста
@pytest.fixture
def driver():
    drv = create_chrome()   # открыть Chrome
    yield drv               # передать браузер тесту
    drv.quit()              # закрыть браузер после теста


# Фикстура: путь к папке скриншотов
@pytest.fixture
def shots():
    return SHOTS
