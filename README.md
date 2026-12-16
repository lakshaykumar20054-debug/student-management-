# Student Management System — Python, SQLite & Analytics Dashboard

A modular student-record management application built with Python OOP and SQLite, paired with a responsive portfolio analytics dashboard.

> **Demo-data note:** The dashboard uses synthetic sample records and illustrative KPI/trend values. It is a portfolio demonstration, not live institutional data. The Python application uses its own local SQLite database and starts empty.

## Project highlights

- Create, view, search, update and delete student records.
- Validate required fields, age, email and phone number.
- Enforce unique roll numbers and email addresses.
- Store records persistently in a local SQLite database.
- View summary KPIs: total students, distinct courses and average age.
- Export saved records to CSV for Excel and reporting.
- Responsive dark navy and teal dashboard with search, course/status filters, enrolment trend, course distribution and sample student directory.
- Export dashboard demonstration records to CSV.
- Automated unit tests for database operations and validation.

## Dashboard preview

Open [dashboard.html](dashboard.html) in a browser, or use the GitHub Pages site if Pages is enabled for this repository.

The dashboard is intentionally labelled as a **synthetic demonstration**. Its illustrative metrics and sample directory are not calculated from the private local SQLite database.

## Run the Python application

Requirements: Python 3.9 or later. No third-party packages are required.

1. Clone or download this repository.
2. Open the repository root in VS Code.
3. Open a terminal in that folder.
4. Run:

```bash
python main.py
```

On Windows, use `py main.py` if `python` is not recognised.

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

## Run automated tests

Run from the repository root:

```bash
python -m unittest discover -s tests -v
```

The test suite checks adding, reading, searching, updating, deleting, duplicate roll-number protection, invalid email rejection, summary statistics and CSV export. Tests use a temporary database so they do not modify the application's local records.

## Data storage and privacy

- The application creates `students.db` automatically beside the Python files.
- The database is excluded from Git by `.gitignore`.
- CSV exports are also excluded from Git.
- The repository does not include real student personal information. Use only records you are authorised to store; use fictional records for demonstrations.

## Project structure

```text
student-management-/
├── assets/
│   └── student-management-preview.svg
├── tests/
│   └── test_student_database.py
├── dashboard.html
├── database.py
├── index.html
├── main.py
├── requirements.txt
├── student.py
├── studentdao.py
├── student model.py
└── style.css
```

## Technology and concepts

Python, object-oriented programming, dataclasses, input validation, exception handling, SQLite, SQL CRUD, parameterised queries, database constraints, indexes, CSV export, unit testing, HTML and CSS.

## Scope and limitations

This is an educational local application and portfolio demonstration. It is not a production student-information system. It does not include authentication, role-based access, cloud hosting, multi-user concurrency management or a live connection between the sample dashboard and SQLite.

## Author

Lakshay Kumar · [GitHub](https://github.com/lakshaykumar20054-debug)
