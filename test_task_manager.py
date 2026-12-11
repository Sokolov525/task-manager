import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
import task_manager as tm


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.file = Path(self.temp.name) / "tasks.json"
        patcher = patch.object(tm, "FILE", self.file)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.tasks = []

    def test_add_task(self):
        tm.add_task(self.tasks, "Study Python")
        self.assertEqual(len(self.tasks), 1)

    def test_complete_task(self):
        tm.add_task(self.tasks, "Study Python")
        tm.complete_task(self.tasks, 1)
        self.assertTrue(self.tasks[0]["done"])

    def test_delete_task(self):
        tm.add_task(self.tasks, "Study Python")
        tm.delete_task(self.tasks, 1)
        self.assertEqual(self.tasks, [])

    def test_search_task(self):
        tm.add_task(self.tasks, "Study Python")
        result = tm.search_tasks(self.tasks, "python")
        self.assertEqual(len(result), 1)

    def test_save_and_load(self):
        tm.add_task(self.tasks, "Read book")
        self.assertEqual(tm.load_tasks(), self.tasks)

    def test_empty_storage(self):
        self.assertEqual(tm.load_tasks(), [])


if __name__ == "__main__":
    unittest.main()
