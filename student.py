"""Student model and input validation helpers."""
from dataclasses import dataclass
import re

@dataclass
class Student:
    roll_no: str
    name: str
    age: int
    course: str
    email: str
    phone: str

    def validate(self):
        self.roll_no = str(self.roll_no).strip()
        self.name = str(self.name).strip()
        self.course = str(self.course).strip()
        self.email = str(self.email).strip().lower()
        self.phone = str(self.phone).strip()
        if not self.roll_no:
            raise ValueError("Roll number is required.")
        if not self.name:
            raise ValueError("Student name is required.")
        if not isinstance(self.age, int) or not 1 <= self.age <= 120:
            raise ValueError("Age must be a whole number between 1 and 120.")
        if not self.course:
            raise ValueError("Course is required.")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", self.email):
            raise ValueError("Enter a valid email address.")
        if not re.fullmatch(r"[0-9+()\-\s]{7,20}", self.phone):
            raise ValueError("Enter a valid phone number (7–20 characters).")
        return self
