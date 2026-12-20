# Лабораторная работа № 5 — Модульное тестирование

Модифицирована функция решения биквадратного уравнения из ЛР №1: расчёт отделён от ввода-вывода, ввод и вывод передаются в виде зависимостей.

```bash
python -m venv .venv
# активировать окружение:
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
python -m behave --no-color
```

Pytest: 7 модульных тестов, включая 2 с Mock. Behave: 3 сценария.

[Условие](https://github.com/ugapanyuk/BKIT_2022/wiki/lab_python_test) · [Отчёт DOCX](lab_report.docx) · [Отчёт PDF](lab_report.pdf).
