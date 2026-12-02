"""Общие функции: запуск стенда в фоновом потоке и создание Chrome через webdriver-manager."""
import os          # чтение переменных окружения (HEADLESS)
import threading   # фоновый поток для веб-сервера

from selenium import webdriver                                # управление браузером
from selenium.webdriver.chrome.service import Service          # служба, запускающая chromedriver
from webdriver_manager.chrome import ChromeDriverManager       # автоматическая загрузка chromedriver
from werkzeug.serving import make_server                       # HTTP-сервер для Flask-приложения


# Поток, в котором работает тестовый стенд, пока выполняются тесты
class ServerThread(threading.Thread):
    def __init__(self, app, port):
        super().__init__(daemon=True)   # daemon: поток завершится вместе с программой
        self.server = make_server("127.0.0.1", port, app)   # сервер на локальном адресе и порту

    def run(self):
        self.server.serve_forever()     # обрабатывать запросы, пока сервер не остановят

    def stop(self):
        self.server.shutdown()          # остановить сервер после тестов


# Создание управляемого браузера Chrome
def create_chrome():
    options = webdriver.ChromeOptions()          # настройки запуска браузера
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")   # режим без окна (нужен в CI, ЛР9)
    options.add_argument("--window-size=1280,800")   # одинаковый размер окна для скриншотов
    service = Service(ChromeDriverManager().install())   # драйвер под установленную версию Chrome
    driver = webdriver.Chrome(service=service, options=options)   # запуск браузера
    driver.implicitly_wait(0)    # неявные ожидания отключены, используются явные (WebDriverWait)
    return driver                # объект для управления браузером
