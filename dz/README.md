# Домашнее задание — Go: менеджер учебных задач

Консольный проект с сохранением списка в JSON. Поддерживаются добавление,
просмотр, отметка выполнения и подсчёт статистики учебных задач.

## Запуск

Установите [Go](https://go.dev/doc/install) версии 1.22 или новее.
Откройте папку в любой среде разработки (например, VS Code с расширением Go).
В терминале:

```bash
go version
go build -o study-tasks .
./study-tasks -file tasks.json add "Подготовить РК-1"
./study-tasks -file tasks.json add "Проверить ДЗ"
./study-tasks -file tasks.json list
./study-tasks -file tasks.json done 1
./study-tasks -file tasks.json stats
go test -v ./...
```

В Windows вместо `./study-tasks` используйте `./study-tasks.exe`
(при сборке `go build -o study-tasks.exe .`). Флаг `-file` необязателен:
по умолчанию используется `tasks.json`. Создаваемый файл не хранится в Git.

В проекте использованы структуры, методы, срезы, указатели, циклы,
множественные возвращаемые значения, интерфейс `io.Writer`, обработка
ошибок и пакеты стандартной библиотеки. Внешних зависимостей нет.
Три теста проверяют методы, командный интерфейс с записью JSON и ошибки.

[Условие](https://github.com/ugapanyuk/courses_content/wiki/DZ) · [Отчёт DOCX](lab_report.docx) · [Отчёт PDF](lab_report.pdf).
