"""SQLite data layer. Database is created automatically on first run."""
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB = BASE_DIR / "students.db"

class StudentDatabase:
    def __init__(self, db_path=DEFAULT_DB):
        self.db_path = str(db_path)
        self._create_table()

    def _connect(self):
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def _create_table(self):
        with self._connect() as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    roll_no TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    age INTEGER NOT NULL CHECK(age BETWEEN 1 AND 120),
                    course TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    phone TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            con.execute("CREATE INDEX IF NOT EXISTS idx_students_name ON students(name)")
            con.execute("CREATE INDEX IF NOT EXISTS idx_students_course ON students(course)")

    @staticmethod
    def _values(student):
        student.validate()
        return (student.roll_no, student.name, student.age, student.course, student.email, student.phone)

    def add_student(self, student):
        values = self._values(student)
        with self._connect() as con:
            con.execute("INSERT INTO students (roll_no,name,age,course,email,phone) VALUES (?,?,?,?,?,?)", values)

    def get_all_students(self):
        with self._connect() as con:
            return [dict(row) for row in con.execute("SELECT * FROM students ORDER BY roll_no COLLATE NOCASE").fetchall()]

    def get_student(self, roll_no):
        with self._connect() as con:
            row = con.execute("SELECT * FROM students WHERE roll_no = ?", (str(roll_no).strip(),)).fetchone()
            return dict(row) if row else None

    def search_students(self, keyword):
        term = f"%{str(keyword).strip()}%"
        with self._connect() as con:
            rows = con.execute("""SELECT * FROM students
                WHERE roll_no LIKE ? OR name LIKE ? OR course LIKE ? OR email LIKE ?
                ORDER BY name COLLATE NOCASE""", (term, term, term, term)).fetchall()
            return [dict(row) for row in rows]

    def update_student(self, student):
        values = self._values(student)
        with self._connect() as con:
            cur = con.execute("""UPDATE students SET name=?, age=?, course=?, email=?, phone=?,
                updated_at=CURRENT_TIMESTAMP WHERE roll_no=?""",
                (values[1], values[2], values[3], values[4], values[5], values[0]))
            return cur.rowcount > 0

    def delete_student(self, roll_no):
        with self._connect() as con:
            cur = con.execute("DELETE FROM students WHERE roll_no = ?", (str(roll_no).strip(),))
            return cur.rowcount > 0

    def get_stats(self):
        with self._connect() as con:
            total = con.execute("SELECT COUNT(*) FROM students").fetchone()[0]
            courses = con.execute("SELECT COUNT(DISTINCT course) FROM students").fetchone()[0]
            average = con.execute("SELECT ROUND(AVG(age), 1) FROM students").fetchone()[0]
            return {"total": total, "courses": courses, "average_age": average or 0}

    def export_csv(self, destination):
        rows = self.get_all_students()
        fields = ["roll_no", "name", "age", "course", "email", "phone", "created_at", "updated_at"]
        with open(destination, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        return len(rows)
