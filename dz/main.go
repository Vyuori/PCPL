// Консольный менеджер учебных задач. Задачи хранятся в JSON.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"strconv"
	"strings"
)

// Task описывает одну учебную задачу; теги управляют представлением JSON.
type Task struct {
	ID    int    `json:"id"`
	Title string `json:"title"`
	Done  bool   `json:"done"`
}

// TaskList — именованный тип среза. Методы меняют его через указатель.
type TaskList []Task

// Add добавляет непустую задачу с уникальным возрастающим ID.
func (tasks *TaskList) Add(title string) (int, error) {
	title = strings.TrimSpace(title)
	if title == "" {
		return 0, errors.New("название не может быть пустым")
	}
	nextID := 1
	for _, task := range *tasks {
		if task.ID >= nextID {
			nextID = task.ID + 1
		}
	}
	*tasks = append(*tasks, Task{ID: nextID, Title: title})
	return nextID, nil
}

// Complete по идентификатору отмечает задачу выполненной.
func (tasks TaskList) Complete(id int) error {
	for i := range tasks {
		if tasks[i].ID == id {
			tasks[i].Done = true
			return nil
		}
	}
	return fmt.Errorf("задача №%d не найдена", id)
}

// Stats возвращает две величины: количество всех и завершённых задач.
func (tasks TaskList) Stats() (total, done int) {
	for _, task := range tasks {
		if task.Done {
			done++
		}
	}
	return len(tasks), done
}

// load читает JSON; отсутствие файла означает новый список.
func load(path string) (TaskList, error) {
	data, err := os.ReadFile(path)
	if errors.Is(err, os.ErrNotExist) {
		return TaskList{}, nil
	}
	if err != nil {
		return nil, err
	}
	var tasks TaskList
	if err := json.Unmarshal(data, &tasks); err != nil {
		return nil, fmt.Errorf("неверный JSON: %w", err)
	}
	return tasks, nil
}

// save сначала пишет во временный файл, затем заменяет прежний.
// Поэтому ошибка записи не уничтожает старый список.
func save(path string, tasks TaskList) error {
	data, err := json.MarshalIndent(tasks, "", "  ")
	if err != nil {
		return err
	}
	file, err := os.CreateTemp(filepath.Dir(path), ".tasks-*")
	if err != nil {
		return err
	}
	defer os.Remove(file.Name()) // Удалить временный файл при ошибке.
	_, writeErr := file.Write(append(data, '\n'))
	closeErr := file.Close()
	if writeErr != nil {
		return writeErr
	}
	if closeErr != nil {
		return closeErr
	}
	return os.Rename(file.Name(), path)
}

// run отделяет обработку команд от main, позволяя тестировать её
// с буфером вместо стандартного вывода (интерфейс io.Writer).
func run(args []string, out io.Writer) error {
	flags := flag.NewFlagSet("study-tasks", flag.ContinueOnError)
	flags.SetOutput(out)
	path := flags.String("file", "tasks.json", "файл задач")
	flags.Usage = func() {
		fmt.Fprintln(out, "Команды: add <название>, list, done <ID>, stats")
		flags.PrintDefaults()
	}
	if err := flags.Parse(args); err != nil {
		if errors.Is(err, flag.ErrHelp) {
			return nil
		}
		return err
	}
	commands := flags.Args()
	if len(commands) == 0 {
		flags.Usage()
		return nil
	}
	tasks, err := load(*path)
	if err != nil {
		return err
	}

	// switch выбирает действие; только изменяющие команды сохраняют JSON.
	switch commands[0] {
	case "add":
		id, err := tasks.Add(strings.Join(commands[1:], " "))
		if err != nil {
			return err
		}
		if err := save(*path, tasks); err != nil {
			return err
		}
		fmt.Fprintf(out, "Добавлена задача №%d\n", id)
	case "list":
		if len(commands) != 1 {
			return errors.New("list не принимает аргументов")
		}
		if len(tasks) == 0 {
			fmt.Fprintln(out, "Список задач пуст")
		}
		for _, task := range tasks {
			status := " "
			if task.Done {
				status = "x"
			}
			fmt.Fprintf(out, "[%s] %d. %s\n", status, task.ID, task.Title)
		}
	case "done":
		if len(commands) != 2 {
			return errors.New("укажите ID задачи")
		}
		id, err := strconv.Atoi(commands[1])
		if err != nil || id < 1 {
			return errors.New("ID должен быть положительным целым")
		}
		if err := tasks.Complete(id); err != nil {
			return err
		}
		if err := save(*path, tasks); err != nil {
			return err
		}
		fmt.Fprintf(out, "Задача №%d выполнена\n", id)
	case "stats":
		if len(commands) != 1 {
			return errors.New("stats не принимает аргументов")
		}
		total, done := tasks.Stats()
		fmt.Fprintf(out, "Всего: %d; выполнено: %d; осталось: %d\n",
			total, done, total-done)
	default:
		return fmt.Errorf("неизвестная команда: %s", commands[0])
	}
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "Ошибка:", err)
		os.Exit(1)
	}
}
