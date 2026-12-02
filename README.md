# TPO autotests

Автотесты из лабораторных работ по тестированию ПО (Московский Политех, гр. 231-3310).

| Папка | Что тестируется | Инструменты |
|---|---|---|
| `lab3_login` | Страница логина (Flask-стенд) | Selenium WebDriver, pytest |
| `lab4_contact_form` | Контактная форма, Page Object | Selenium WebDriver, pytest |
| `lab5_api` | REST API JSONPlaceholder | requests, pytest |
| `lab6_unit` | Класс `Calculator` | pytest, параметризация |

Запуск локально:

```bash
pip install -r requirements.txt
pytest -v
```

CI: `.github/workflows/run-tests.yml` — тесты запускаются на каждый push в `main`.
# tpo-autotests
Автотесты ЛР по тестированию ПО (Selenium, API, unit) с GitHub Actions
