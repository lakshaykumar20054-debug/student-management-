"""Student Management System — run with: python main.py"""
import sqlite3
from pathlib import Path
from student import Student
from database import StudentDatabase

db = StudentDatabase()

def line():
    print("-" * 76)

def show_students(rows):
    if not rows:
        print("\nNo student records found.")
        return
    line()
    print(f"{'ROLL NO':<12} {'NAME':<20} {'AGE':<5} {'COURSE':<16} {'EMAIL':<23}")
    line()
    for s in rows:
        print(f"{s['roll_no'][:11]:<12} {s['name'][:19]:<20} {s['age']:<5} {s['course'][:15]:<16} {s['email'][:22]:<23}")
    line()
    print(f"Records: {len(rows)}")

def ask_student(existing=None):
    existing = existing or {}
    def ask(label, key, cast=str):
        old = existing.get(key, "")
        raw = input(f"{label} [{old}]: ").strip()
        if not raw and old != "":
            return old
        if not raw:
            raise ValueError(f"{label} is required.")
        return cast(raw)
    return Student(
        roll_no=ask("Roll number", "roll_no"),
        name=ask("Full name", "name"),
        age=ask("Age", "age", int),
        course=ask("Course", "course"),
        email=ask("Email", "email"),
        phone=ask("Phone", "phone"),
    ).validate()

def add():
    print("\nADD NEW STUDENT")
    db.add_student(ask_student())
    print("Student added and saved to database.")

def view():
    show_students(db.get_all_students())

def search():
    keyword = input("Enter roll number, name, course or email: ").strip()
    if not keyword:
        print("Search text cannot be empty.")
        return
    show_students(db.search_students(keyword))

def update():
    roll = input("Enter roll number to update: ").strip()
    old = db.get_student(roll)
    if not old:
        print("No student found with that roll number.")
        return
    print("Press Enter to keep the current value.")
    student = ask_student(old)
    student.roll_no = old["roll_no"]  # Roll number is the primary key and stays unchanged.
    if db.update_student(student):
        print("Student record updated successfully.")

def delete():
    roll = input("Enter roll number to delete: ").strip()
    old = db.get_student(roll)
    if not old:
        print("No student found with that roll number.")
        return
    confirm = input(f"Delete {old['name']} ({roll})? Type YES to confirm: ").strip()
    if confirm == "YES":
        print("Student record deleted." if db.delete_student(roll) else "Record was not deleted.")
    else:
        print("Delete cancelled.")

def dashboard():
    stats = db.get_stats()
    print("\nSTUDENT OVERVIEW")
    line()
    print(f"Total students       : {stats['total']}")
    print(f"Different courses    : {stats['courses']}")
    print(f"Average student age : {stats['average_age']}")
    line()

def export():
    target = Path(__file__).resolve().parent / "students_export.csv"
    count = db.export_csv(target)
    print(f"Exported {count} record(s) to: {target.name}")

def main():
    actions = {"1": add, "2": view, "3": search, "4": update, "5": delete, "6": dashboard, "7": export}
    while True:
        print("\n" + "=" * 42)
        print("       STUDENT MANAGEMENT SYSTEM")
        print("=" * 42)
        print("1. Add student\n2. View all students\n3. Search student\n4. Update student")
        print("5. Delete student\n6. Dashboard / summary\n7. Export records to CSV\n0. Exit")
        choice = input("\nChoose an option: ").strip()
        if choice == "0":
            print("Thank you. Your records are saved in students.db.")
            break
        action = actions.get(choice)
        if not action:
            print("Invalid option. Choose 0–7.")
            continue
        try:
            action()
        except ValueError as exc:
            print(f"Input error: {exc}")
        except sqlite3.IntegrityError as exc:
            message = str(exc).lower()
            if "unique" in message:
                print("A student with this roll number or email already exists.")
            else:
                print(f"Database validation error: {exc}")
        except sqlite3.Error as exc:
            print(f"Database error: {exc}")
        except OSError as exc:
            print(f"File error: {exc}")

if __name__ == "__main__":
    main()
