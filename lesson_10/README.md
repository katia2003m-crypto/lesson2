# Lesson 10 — PageObject + Allure

Проект автотестов на Selenium с использованием паттерна PageObject
и формированием отчётов Allure.

## Требования

- Python 3.10+
- Google Chrome
- Установленные зависимости:

```bash
py -m pip install pytest selenium allure-pytest

## Запуск тестов с формированием отчёта
pytest lesson_10 --alluredir=lesson_10/allure-results

## Просмотр отчёта
allure serve lesson_10/allure-results