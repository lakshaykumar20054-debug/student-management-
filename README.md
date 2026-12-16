# Student Management System — Python + SQLite

A command-line Student Management System built with Python OOP and SQLite. It supports complete student-record CRUD operations, validation, search, a summary dashboard and CSV export.

## Features
- Add student records with roll number, name, age, course, email and phone.
- View all saved student records in a readable table.
- Search by roll number, name, course or email.
- Update existing student details.
- Delete records with an explicit confirmation.
- Validate required fields, age, email and phone number.
- Prevent duplicate roll numbers and email addresses.
- Persist records in a local SQLite database (students.db), created automatically.
- Dashboard with total students, distinct courses and average age.
- Export records to CSV for Excel and reporting.
- Uses parameterized SQL queries and Python's built-in SQLite library.

## Requirements
- Python 3.9 or later
- No third-party packages required.

## Run locally
1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

    python main.py

On Windows, if python is not recognized, try py main.py.

## Menu
| Option | Action |
|---|---|
| 1 | Add student |
| 2 | View all students |
| 3 | Search student |
| 4 | Update student |
| 5 | Delete student |
| 6 | Dashboard / summary |
| 7 | Export records to CSV |
| 0 | Exit |

## Data and privacy
The application starts with an empty database. It does not insert invented student records. Add records that you are authorized to store. The database is saved locally as students.db; this file is intentionally excluded from Git so personal student data is not accidentally published. CSV exports are also excluded from Git.

For a clean demo, add a few clearly identified test records yourself. Do not upload real students' personal information to a public repository.

## Run automated tests

Run the built-in test suite from the repository root:

    python -m unittest discover -s tests -v

The tests cover adding, reading, searching, updating, deleting, duplicate-key protection, validation, summary statistics and CSV export.

## Project structure
    student-management-/
    ├── main.py              # Menu and application workflow
    ├── student.py           # Student model and validation
    ├── database.py          # SQLite database and CRUD operations
    ├── studentdao.py        # Backward-compatible DAO wrapper
    ├── student model.py     # Backward-compatible model import
    ├── requirements.txt     # No external dependencies
    └── README.md

## Technical concepts demonstrated
Python classes and objects, dataclasses, encapsulation, input validation, exception handling, SQLite, SQL CRUD, parameterized queries, indexing, CSV export and modular project structure.

## Limitations
This is an educational local terminal project, not a hosted student-information system. It has no login/role management, cloud synchronization or multi-user access controls. Keep the local database private and backed up.

## Author
Lakshay Kumar · [GitHub](https://github.com/lakshaykumar20054-debug)
