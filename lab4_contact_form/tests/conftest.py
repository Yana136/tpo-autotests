import pathlib
import sys

import pytest

LAB = pathlib.Path(__file__).resolve().parent.parent  # папка lab4_contact_form
sys.path.insert(0, str(LAB))  # чтобы импортировать стенд, driver_factory и pages
from contact_app.app import app                           # noqa: E402
from driver_factory import ServerThread, create_chrome    # noqa: E402

PORT = 5004  # порт стенда
SHOTS = LAB / "screenshots"  # папка для скриншотов
SHOTS.mkdir(exist_ok=True)


# Фикстура: стенд запускается один раз на весь прогон
@pytest.fixture(scope="session")
def base_url():
    server = ServerThread(app, PORT)
    server.start()  # до yield — запустить сервер
    yield f"http://127.0.0.1:{PORT}"  # передать тестам адрес стенда
    server.stop()  # после yield — остановить сервер


# Фикстура: новый Chrome для каждого теста, закрывается после теста
@pytest.fixture
def driver():
    drv = create_chrome()
    yield drv
    drv.quit()


# Фикстура: путь к папке скриншотов
@pytest.fixture
def shots():
    return SHOTS
