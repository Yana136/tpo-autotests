"""Базовый класс Page Object: общие действия со страницей."""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


# Базовый класс: общие действия, которые нужны любой странице
class BasePage:
    # driver — браузер, base_url — адрес сайта, timeout — сколько секунд ждать элементы
    def __init__(self, driver, base_url, timeout=5):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)  # объект явного ожидания

    # Открыть страницу по относительному пути
    def open(self, path=""):
        self.driver.get(self.base_url + path)
        return self

    # Найти элемент, дождавшись его появления в разметке
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    # Найти элемент, дождавшись, что он видим
    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    # Нажать, когда элемент станет кликабельным
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # Очистить поле и ввести текст
    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    # Текст видимого элемента
    def text_of(self, locator):
        return self.find_visible(locator).text

    # Есть ли элемент на странице (без ожидания и без ошибки)
    def is_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    # Сохранить скриншот
    def screenshot(self, path):
        self.driver.save_screenshot(str(path))
