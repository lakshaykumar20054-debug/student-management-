"""Backward-compatible DAO interface using the project SQLite database."""
from database import StudentDatabase

class studentDAO(StudentDatabase):
    """Legacy class name retained so older imports do not break."""
    def insert_student(self, student):
        return self.add_student(student)

    def get_student_by_roll_no(self, roll_no):
        return self.get_student(roll_no)
