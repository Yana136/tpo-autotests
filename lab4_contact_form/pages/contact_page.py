"""Page Object страницы «Форма обратной связи»."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


# Страница контактной формы; наследует общие действия от BasePage
class ContactPage(BasePage):
    PATH = "/contact"  # адрес страницы
    # Локаторы элементов формы (все по стабильному id)
    NAME = (By.ID, "name")
    EMAIL = (By.ID, "email")
    PHONE = (By.ID, "phone")
    TOPIC = (By.ID, "topic")
    MESSAGE = (By.ID, "message")
    AGREE = (By.ID, "agree")
    SUBMIT = (By.ID, "submit-btn")
    SUCCESS = (By.ID, "success")

    # Открыть именно страницу формы
    def open(self):
        return super().open(self.PATH)

    # Заполнить все поля; пустое значение оставляет поле пустым
    def fill_form(self, name="", email="", phone="", topic="", message="", agree=False):
        self.type(self.NAME, name)
        self.type(self.EMAIL, email)
        self.type(self.PHONE, phone)
        if topic:  # тему выбираем только если она передана
            Select(self.find(self.TOPIC)).select_by_visible_text(topic)
        self.type(self.MESSAGE, message)
        checkbox = self.find(self.AGREE)  # флажок нажимаем, только если его состояние нужно изменить
        if checkbox.is_selected() != agree:
            checkbox.click()
        return self  # возвращаем страницу, чтобы писать цепочкой: fill_form(...).submit()

    # Отправить форму и дождаться перезагрузки страницы
    def submit(self):
        form = self.find((By.ID, "contact-form"))
        self.click(self.SUBMIT)
        self.wait.until(EC.staleness_of(form))   # дождаться перезагрузки страницы после отправки
        return self

    # Текст сообщения об успехе
    def success_message(self):
        return self.text_of(self.SUCCESS)

    # Текст ошибки под указанным полем (id вида name-error)
    def error_for(self, field):
        return self.text_of((By.ID, f"{field}-error"))

    # Сколько ошибок показано на странице
    def errors_count(self):
        return len(self.driver.find_elements(By.CSS_SELECTOR, ".error"))
