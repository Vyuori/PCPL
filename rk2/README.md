# Рубежный контроль № 2

Рефакторинг программы РК-1: вычислительная логика вынесена в функции
`query1`, `query2`, `query3`; входные данные передаются аргументами,
а вывод выполняется только в `main()`. Три теста Pytest проверяют
результаты всех запросов, порядок, пустые данные и связи M:N.

```bash
python -m pip install -r requirements.txt
python main.py
python -m pytest -v
```

[Условие](https://github.com/ugapanyuk/courses_current/blob/main/python/rk/pcpl/pcpl_rk_2.pdf) · [Отчёт DOCX](lab_report.docx) · [Отчёт PDF](lab_report.pdf).
