"""ЛР3, задание 3: вход с валидными данными и проверка появления элемента Logout."""
from selenium.webdriver.common.by import By                        # способы поиска элементов
from selenium.webdriver.support import expected_conditions as EC   # условия ожидания
from selenium.webdriver.support.ui import WebDriverWait            # явное ожидание

# валидные учётные данные тестового пользователя
VALID_USER = "student"
VALID_PASSWORD = "Test123!"


# Вспомогательная функция: вход на сайт с указанными логином и паролем
def login(driver, base_url, username, password):
    driver.get(f"{base_url}/login")                                   # открыть страницу логина
    driver.find_element(By.ID, "username").send_keys(username)        # ввести логин
    driver.find_element(By.ID, "password").send_keys(password)        # ввести пароль
    driver.find_element(By.ID, "login-btn").click()                   # нажать «Войти»


# Тест 1: вход с валидными данными — должен появиться элемент Logout
def test_successful_login_shows_logout(driver, base_url, shots):
    login(driver, base_url, VALID_USER, VALID_PASSWORD)
    # ждать до 5 секунд, пока кнопка Logout станет видимой
    logout = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "logout")))
    assert logout.text == "Logout"                                  # на кнопке текст «Logout»
    assert driver.current_url.endswith("/dashboard")                # открыт личный кабинет
    assert "student" in driver.find_element(By.ID, "welcome").text  # приветствие с именем
    driver.save_screenshot(str(shots / "login_success.png"))        # скриншот для отчёта


# Тест 2 (негативный): неверный пароль — должно появиться сообщение об ошибке
def test_invalid_password_shows_error(driver, base_url, shots):
    login(driver, base_url, VALID_USER, "wrong-password")
    # ждать появления сообщения об ошибке
    error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "error")))
    assert error.text == "Неверный логин или пароль"     # правильный текст ошибки
    assert not driver.find_elements(By.ID, "logout")     # кнопки Logout нет — вход не выполнен
    driver.save_screenshot(str(shots / "login_error.png"))   # скриншот для отчёта
