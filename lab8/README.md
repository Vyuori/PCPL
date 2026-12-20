# Лабораторная работа № 8 — Простой Telegram-бот

Учебный помощник с кнопками «Формулы», «Python», «Помощь».
Клавиатура отправляется через Telegram Bot API (`reply_markup.keyboard`).

## Проверка без токена и сети

```bash
python bot.py --demo
python -m unittest -v
```

## Реальный запуск

1. Создать своего бота в Telegram через @BotFather.
2. Установить полученный токен в переменную окружения `BOT_TOKEN` на своём компьютере (не хранить его в коде или Git).
3. Запустить `python bot.py` и послать боту /start.

Используется стандартная библиотека Python. Локальный сценарий и отправка клавиатуры через mock проверены; подключение к реальному Telegram требует собственного токена.

[Условие](https://github.com/ugapanyuk/BKIT_2021/wiki/lab_bot1) · [Отчёт DOCX](lab_report.docx) · [Отчёт PDF](lab_report.pdf).
