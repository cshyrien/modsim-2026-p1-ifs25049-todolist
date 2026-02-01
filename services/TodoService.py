from entities.Todo import Todo
from repositories.TodoRepository import TodoRepository

class TodoService():
    def __init__(self, todo_repository: TodoRepository):
        self.todo_repository = todo_repository

    def show_todos(self):
        todos = self.todo_repository.get_all_todos()
        print("Daftar Todo:")
        if not todos:
            print("- Data todo belum tersedia!")
            return

        for counter, todo in enumerate(todos, start=1):
            print(todo)

    def add_todo(self, title: str):
        new_todo = Todo(title=title)
        self.todo_repository.add_todo(new_todo)

    def remove_todo(self, id: int):
        success = self.todo_repository.remove_todo(id)
        if not success:
            print(f"[!] Gagal menghapus todo dengan ID: {id}.")

    def update_todo(self, id: int, new_title: str):
        todos = self.todo_repository.get_all_todos()
        for todo in todos:
            if todo.id == id:
                todo.title = new_title
                print("Todo berhasil diperbarui.")
                return
        print("Todo dengan ID tersebut tidak ditemukan.")

    def search_todo(self, keyword: str):
        todos = self.todo_repository.get_all_todos()
        if not todos:
            return []

        result = []
        for todo in todos:
            if keyword.lower() in todo.title.lower():
                result.append(todo)

        return result

    def sort_todo(self):
        todos = self.todo_repository.get_all_todos()

        if not todos:
            return []

        return sorted(todos, key=lambda todo: todo.title.lower())


