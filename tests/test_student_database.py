"""Automated tests for the Student Management System data layer."""
import sqlite3
import tempfile
import unittest
from pathlib import Path

from database import StudentDatabase
from student import Student

class StudentDatabaseTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db = StudentDatabase(Path(self.temp_dir.name) / "test.db")

    def tearDown(self):
        self.temp_dir.cleanup()

    def sample(self, roll="101", email="student@example.com", name="Test Student"):
        return Student(roll, name, 21, "Data Analytics", email, "9876543210")

    def test_add_read_and_search(self):
        self.db.add_student(self.sample())
        self.assertEqual(self.db.get_student("101")["name"], "Test Student")
        self.assertEqual(len(self.db.search_students("Analytics")), 1)

    def test_update_record(self):
        self.db.add_student(self.sample())
        changed = Student("101", "Updated Student", 22, "MBA", "updated@example.com", "9876543211")
        self.assertTrue(self.db.update_student(changed))
        self.assertEqual(self.db.get_student("101")["name"], "Updated Student")

    def test_duplicate_roll_number_is_rejected(self):
        self.db.add_student(self.sample())
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.add_student(self.sample(email="another@example.com"))

    def test_delete_record(self):
        self.db.add_student(self.sample())
        self.assertTrue(self.db.delete_student("101"))
        self.assertIsNone(self.db.get_student("101"))

    def test_stats_and_csv_export(self):
        self.db.add_student(self.sample())
        self.assertEqual(self.db.get_stats()["total"], 1)
        output = Path(self.temp_dir.name) / "students.csv"
        self.assertEqual(self.db.export_csv(output), 1)
        self.assertTrue(output.exists())

    def test_invalid_email_is_rejected(self):
        with self.assertRaises(ValueError):
            self.db.add_student(self.sample(email="not-an-email"))

if __name__ == "__main__":
    unittest.main()
