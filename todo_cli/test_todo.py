import unittest
import os
from todo_cli.todo import add_task, list_tasks, delete_task, load_tasks

TEST_TASKS_FILE = "test_tasks.json"

class TestTodo(unittest.TestCase):

    def setUp(self):
        if os.path.exists(TEST_TASKS_FILE):
            os.remove(TEST_TASKS_FILE)

    def tearDown(self):
        if os.path.exists(TEST_TASKS_FILE):
            os.remove(TEST_TASKS_FILE)

    def test_add_task(self):
        add_task("Test Task", filename=TEST_TASKS_FILE)
        tasks = load_tasks(filename=TEST_TASKS_FILE)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["task"], "Test Task")

    def test_delete_task(self):
        add_task("Task to delete", filename=TEST_TASKS_FILE)
        delete_task(1, filename=TEST_TASKS_FILE)
        tasks = load_tasks(filename=TEST_TASKS_FILE)
        self.assertEqual(len(tasks), 0)

    def test_delete_task_invalid_index(self):
        add_task("Task 1", filename=TEST_TASKS_FILE)
        delete_task(0, filename=TEST_TASKS_FILE) # Should not delete
        tasks = load_tasks(filename=TEST_TASKS_FILE)
        self.assertEqual(len(tasks), 1)

        delete_task(-1, filename=TEST_TASKS_FILE) # Should not delete
        tasks = load_tasks(filename=TEST_TASKS_FILE)
        self.assertEqual(len(tasks), 1)

if __name__ == "__main__":
    unittest.main()
