# Лабораторная работа № 6–7 — Паттерны и модульное тестирование

Предметная область: учебная модель заказа книги. Реализованы три паттерна:
- Factory Method — выбор способа доставки с помощью конкретной фабрики.
- Adapter — преобразование стоимости старого сервиса из копеек в рубли.
- Strategy — взаимозаменяемые способы расчёта скидки.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python patterns.py
python -m pytest -v
python -m behave --no-color
```

Pytest: 6 тестов (2 с Mock); Behave: 3 сценария. Цены учебные, без внешнего API.

[Условие](https://github.com/ugapanyuk/BKIT_2021/wiki/lab_python_test) · [Отчёт DOCX](lab_report.docx) · [Отчёт PDF](lab_report.pdf).
