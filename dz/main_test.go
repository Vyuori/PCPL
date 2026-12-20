// Проверки бизнес-логики и консольного интерфейса.
package main

import (
	"bytes"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestTaskList(t *testing.T) {
	tasks := TaskList{}
	id, err := tasks.Add("  РК-1  ")
	if err != nil || id != 1 || tasks[0].Title != "РК-1" {
		t.Fatalf("Add: %v, %v, %v", id, err, tasks)
	}
	if _, err := tasks.Add(" "); err == nil {
		t.Fatal("Пустое название принято")
	}
	if err := tasks.Complete(1); err != nil {
		t.Fatal(err)
	}
	total, done := tasks.Stats()
	if total != 1 || done != 1 {
		t.Fatalf("Stats: %d, %d", total, done)
	}
	if err := tasks.Complete(99); err == nil {
		t.Fatal("Несуществующая задача принята")
	}
}

func TestCLI(t *testing.T) {
	path := filepath.Join(t.TempDir(), "tasks.json")
	// Каждый вызов run заново считывает файл: проверяется сохранение.
	cases := []struct {
		args []string
		want string
	}{
		{[]string{"list"}, "Список задач пуст"},
		{[]string{"add", "РК-1"}, "Добавлена задача №1"},
		{[]string{"add", "ДЗ"}, "Добавлена задача №2"},
		{[]string{"done", "1"}, "Задача №1 выполнена"},
		{[]string{"list"}, "[x] 1. РК-1\n[ ] 2. ДЗ"},
		{[]string{"stats"}, "Всего: 2; выполнено: 1; осталось: 1"},
	}
	for _, tc := range cases {
		var out bytes.Buffer
		if err := run(append([]string{"-file", path}, tc.args...), &out); err != nil {
			t.Fatal(err)
		}
		if !strings.Contains(out.String(), tc.want) {
			t.Fatalf("%v: %q, ожидается %q", tc.args, out.String(), tc.want)
		}
	}
}

func TestErrors(t *testing.T) {
	path := filepath.Join(t.TempDir(), "tasks.json")
	var out bytes.Buffer
	for _, args := range [][]string{{"add"}, {"done", "abc"}, {"done", "1"}, {"bad"}} {
		if err := run(append([]string{"-file", path}, args...), &out); err == nil {
			t.Fatalf("нет ошибки для %v", args)
		}
	}
	if _, err := os.Stat(path); !os.IsNotExist(err) {
		t.Fatalf("Некорректные команды создали файл: %v", err)
	}
	if err := os.WriteFile(path, []byte("bad json"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := run([]string{"-file", path, "list"}, &out); err == nil {
		t.Fatal("Повреждённый JSON не обнаружен")
	}
}
