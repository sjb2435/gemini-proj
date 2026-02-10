import unittest
import json
import os
from unittest.mock import patch, mock_open

# Import the TodoListManager from the application file
from todo_app import TodoListManager

class TestTodoListManager(unittest.TestCase):
    def setUp(self):
        # This setup will be run before each test method
        self.test_file = 'test_todos.json'
        # Ensure no test_todos.json exists from previous runs
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def tearDown(self):
        # This teardown will be run after each test method
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_initialization_no_file(self):
        # Test if manager initializes correctly when no data file exists
        manager = TodoListManager(self.test_file)
        self.assertEqual(manager.todos, [])
        self.assertEqual(manager.next_id, 1)

    def test_initialization_with_existing_file(self):
        # Create a dummy data file for testing
        dummy_data = [
            {'id': 1, 'description': 'Buy groceries', 'completed': False},
            {'id': 2, 'description': 'Walk the dog', 'completed': True}
        ]
        with open(self.test_file, 'w', encoding='utf-8') as f:
            json.dump(dummy_data, f)

        manager = TodoListManager(self.test_file)
        self.assertEqual(len(manager.todos), 2)
        self.assertEqual(manager.next_id, 3) # Should be max_id + 1

    def test_add_todo(self):
        manager = TodoListManager(self.test_file)
        todo = manager.add_todo("Learn Python")
        self.assertEqual(todo['description'], "Learn Python")
        self.assertFalse(todo['completed'])
        self.assertEqual(todo['id'], 1)
        self.assertEqual(len(manager.todos), 1)
        self.assertEqual(manager.next_id, 2)

        todo2 = manager.add_todo("Write tests")
        self.assertEqual(todo2['description'], "Write tests")
        self.assertFalse(todo2['completed'])
        self.assertEqual(todo2['id'], 2)
        self.assertEqual(len(manager.todos), 2)
        self.assertEqual(manager.next_id, 3)

        # Check if saved to file
        with open(self.test_file, 'r', encoding='utf-8') as f:
            saved_todos = json.load(f)
            self.assertEqual(len(saved_todos), 2)
            self.assertEqual(saved_todos[0]['description'], "Learn Python")

    def test_list_todos(self):
        manager = TodoListManager(self.test_file)
        manager.add_todo("Task A")
        manager.add_todo("Task B")
        todos = manager.list_todos()
        self.assertEqual(len(todos), 2)
        self.assertEqual(todos[0]['description'], "Task A")
        self.assertEqual(todos[1]['description'], "Task B")

    def test_mark_todo_complete(self):
        manager = TodoListManager(self.test_file)
        manager.add_todo("Unfinished task") # ID 1
        manager.add_todo("Another unfinished task") # ID 2

        self.assertTrue(manager.mark_todo_complete(1))
        self.assertTrue(manager.todos[0]['completed'])
        self.assertFalse(manager.todos[1]['completed']) # Ensure other is not affected

        # Test marking a non-existent todo
        self.assertFalse(manager.mark_todo_complete(99))

        # Check if saved to file
        manager_reloaded = TodoListManager(self.test_file)
        self.assertTrue(manager_reloaded.todos[0]['completed'])

    def test_delete_todo(self):
        manager = TodoListManager(self.test_file)
        manager.add_todo("Task to delete") # ID 1
        manager.add_todo("Task to keep")    # ID 2

        self.assertTrue(manager.delete_todo(1))
        self.assertEqual(len(manager.todos), 1)
        self.assertEqual(manager.todos[0]['description'], "Task to keep")

        # Test deleting a non-existent todo
        self.assertFalse(manager.delete_todo(99))
        self.assertEqual(len(manager.todos), 1) # Should not change

        # Check if saved to file
        manager_reloaded = TodoListManager(self.test_file)
        self.assertEqual(len(manager_reloaded.todos), 1)
        self.assertEqual(manager_reloaded.todos[0]['description'], "Task to keep")

    def test_save_and_load_consistency(self):
        manager = TodoListManager(self.test_file)
        manager.add_todo("Task 1")
        manager.add_todo("Task 2")
        manager.mark_todo_complete(1)
        
        # Create a new manager instance to load from the same file
        manager_reloaded = TodoListManager(self.test_file)

        self.assertEqual(len(manager_reloaded.todos), 2)
        self.assertEqual(manager_reloaded.todos[0]['description'], "Task 1")
        self.assertTrue(manager_reloaded.todos[0]['completed'])
        self.assertEqual(manager_reloaded.todos[1]['description'], "Task 2")
        self.assertFalse(manager_reloaded.todos[1]['completed'])
        self.assertEqual(manager_reloaded.next_id, 3)


if __name__ == '__main__':
    unittest.main()
