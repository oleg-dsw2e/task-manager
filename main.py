import json


class Task:
    def __init__(self, title):
        self.title = title
        self.is_done = "Не выполнено"

    def mark_done(self):
        self.is_done = "Выполнено"


class TaskManager:
    def __init__(self, filename):
        self.filename = filename
        self.tasks = []
        self.load_from_file()

    def add_task(self, title):
        new_task = Task(title)
        self.tasks.append(new_task)
        print(f'Задача "{title}" добавлена.')

    def mark_task_done(self, title):
        for task in self.tasks:
            if task.title == title:
                task.mark_done()
                print(f'Задача "{title}" отмечена как выполненная.')
                return
        print(f'Задача "{title}" не найдена.')

    def show_tasks(self):
        if not self.tasks:
            print("Список задач пуст.")
            return

        for i, task in enumerate(self.tasks, 1):
            print(f'{i}. {task.title} - {task.is_done}')

    def save_to_file(self):
        data = [{"title": task.title, "is_done": task.is_done}
                for task in self.tasks]
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.tasks = []
                for item in data:
                    task = Task(item["title"])
                    task.is_done = item["is_done"]
                    self.tasks.append(task)
        except FileNotFoundError:
            self.tasks = []


def main():
    manager = TaskManager("tasks.json")

    while True:
        command = input("Введите команду: ").strip().lower()

        if command == "add":
            title = input("Введите название задачи: ").strip()
            if title:
                manager.add_task(title)
            else:
                print("Название задачи не может быть пустым.")

        elif command == "done":
            title = input("Введите название задачи: ").strip()
            manager.mark_task_done(title)

        elif command == "show":
            manager.show_tasks()

        elif command == "exit":
            manager.save_to_file()
            print("Данные сохранены. Программа завершена.")
            break

        else:
            print("Неизвестная команда. Доступные команды: add, done, show, exit")


if __name__ == "__main__":
    main()
