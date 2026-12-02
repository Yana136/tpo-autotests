"""ЛР3, задание 2: инициализация Chrome через WebDriver, открытие страницы и закрытие браузера."""
import pathlib
import sys

# добавить папку лабораторной в пути поиска модулей, чтобы импортировать стенд
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from login_app.app import app                            # Flask-приложение (стенд)
from driver_factory import ServerThread, create_chrome   # запуск стенда и браузера

URL = "http://127.0.0.1:5003/login"   # адрес страницы логина

server = ServerThread(app, 5003)   # подготовить сервер стенда на порту 5003
server.start()                     # запустить стенд в фоне
driver = create_chrome()           # открыть Chrome через WebDriver
try:
    driver.get(URL)                # перейти на страницу логина
    # вывести версию браузера, текущий адрес и заголовок страницы
    print("Браузер:", driver.capabilities["browserName"], driver.capabilities["browserVersion"])
    print("Открыта страница:", driver.current_url)
    print("Заголовок страницы:", driver.title)
    shots = pathlib.Path(__file__).resolve().parent / "screenshots"
    shots.mkdir(exist_ok=True)                        # папка для скриншотов
    driver.save_screenshot(str(shots / "open_page.png"))   # скриншот открытой страницы
finally:
    driver.quit()     # закрыть браузер (выполняется даже при ошибке)
    server.stop()     # остановить стенд
    print("Браузер закрыт")
