import json
import os

class TodoListManager:
    def __init__(self, data_file='todos.json'):
        self.data_file = data_file
        self.todos = self._load_todos()
        self.next_id = self._get_next_id()

    def _load_todos(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def _save_todos(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.todos, f, indent=4)

    def _get_next_id(self):
        return max([todo['id'] for todo in self.todos]) + 1 if self.todos else 1

    def add_todo(self, description):
        todo = {'id': self.next_id, 'description': description, 'completed': False}
        self.todos.append(todo)
        self.next_id += 1
        self._save_todos()
        return todo

    def list_todos(self):
        return self.todos

    def mark_todo_complete(self, todo_id):
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = True
                self._save_todos()
                return True
        return False

    def delete_todo(self, todo_id):
        initial_len = len(self.todos)
        self.todos = [todo for todo in self.todos if todo['id'] != todo_id]
        if len(self.todos) < initial_len:
            self._save_todos()
            return True
        return False

if __name__ == '__main__':
    manager = TodoListManager()

    print("Todo List CLI")
    print("Commands: add <description>, list, complete <id>, delete <id>, exit")

    while True:
        command = input("> ").strip().split(maxsplit=1)
        action = command[0].lower()

        if action == 'add':
            if len(command) > 1:
                description = command[1]
                manager.add_todo(description)
                print(f"Added: '{description}'")
            else:
                print("Usage: add <description>")
        elif action == 'list':
            todos = manager.list_todos()
            if todos:
                for todo in todos:
                    status = "[x]" if todo['completed'] else "[ ]"
                    print(f"{status} {todo['id']}: {todo['description']}")
            else:
                print("No todos yet!")
        elif action == 'complete':
            if len(command) > 1 and command[1].isdigit():
                todo_id = int(command[1])
                if manager.mark_todo_complete(todo_id):
                    print(f"Marked todo {todo_id} as complete.")
                else:
                    print(f"Todo {todo_id} not found.")
            else:
                print("Usage: complete <id>")
        elif action == 'delete':
            if len(command) > 1 and command[1].isdigit():
                todo_id = int(command[1])
                if manager.delete_todo(todo_id):
                    print(f"Deleted todo {todo_id}.")
                else:
                    print(f"Todo {todo_id} not found.")
            else:
                print("Usage: delete <id>")
        elif action == 'exit':
            print("Goodbye!")
            break
        else:
            print("Unknown command. Type 'list' for commands.")