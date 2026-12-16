# Student Management System

A portfolio project by **Lakshay Kumar** demonstrating Python OOP, SQL CRUD, validation, database design, a REST API and an interactive analytics dashboard.

## Live project
- [Live analytics dashboard](https://lakshaykumar20054-debug.github.io/student-management-/dashboard.html)
- [Project overview](https://lakshaykumar20054-debug.github.io/student-management-/)
- [GitHub source code](https://github.com/lakshaykumar20054-debug/student-management-)
- [API health check](https://student-management-api-ykin.onrender.com/api/health)

## Project overview
This repository contains two related implementations:
1. **Python terminal application:** manages records in a local SQLite database.
2. **Hosted web dashboard:** reads fictional portfolio records from PostgreSQL through a FastAPI REST API. It provides summary KPIs, course distribution, monthly record activity, search, filtering and CSV export.

The local SQLite database and hosted PostgreSQL database are separate data stores. The web dashboard does not read the local SQLite file.

## Key features
- Create, read, search, update and delete student records.
- Input validation for required fields, age, email and phone.
- Unique roll number and email constraints.
- Parameterised SQL queries and database indexes.
- Summary reporting: student count, average age and course count.
- Search and course filters on the dashboard.
- CSV export for spreadsheet analysis.
- Responsive dark navy and teal interface.
- Hosted REST API with admin-key protection for database writes.
- Temporary demo CRUD so visitors can try add, edit and delete without changing hosted records.
- Automated unit tests for the SQLite data layer.

## Try the recruiter demo
1. Open the [live dashboard](https://lakshaykumar20054-debug.github.io/student-management-/dashboard.html).
2. Select **Try Demo CRUD**.
3. Use **Add Student**, **Edit** or **Delete** in the directory.
4. Select **Reset Demo** or refresh the page to reload the hosted records. Demo changes are temporary and are not saved to PostgreSQL.

The dashboard is read-only by default. Permanent database changes require the private admin API key. Never publish the admin key in this repository or share it with recruiters.

## Technology stack
| Area | Technology |
|---|---|
| Application | Python 3.9+ |
| Programming | OOP, dataclasses, validation, exception handling |
| Local database | SQLite |
| Hosted database | PostgreSQL (Neon) |
| API | FastAPI, Pydantic, psycopg |
| Front end | HTML, CSS, JavaScript |
| Hosting | GitHub Pages (front end), Render (API) |
| Reporting | SQL aggregates, dashboard visuals, CSV |
| Testing | Python unittest |

## Run the Python application locally
The local SQLite application uses only the Python standard library.

```bash
git clone https://github.com/lakshaykumar20054-debug/student-management-.git
cd student-management-
python main.py
```

On Windows, use `py main.py` if `python` is not recognised. The application creates `students.db` automatically.

## Run automated tests
```bash
python -m unittest discover -s tests -v
```
Tests use a temporary database and do not change application records.

## Run the hosted API locally
Install the dependencies and provide your own PostgreSQL connection string and private admin key through environment variables. Do not commit secrets or paste them into public files.

```bash
python -m pip install -r requirements.txt
uvicorn api:app --reload
```

Set `DATABASE_URL` and `ADMIN_API_KEY` in your local environment before starting the API. The database user needs permission to create the `students` table and indexes on first startup.

## Automated checks
GitHub Actions runs the SQLite unit-test suite on pushes and pull requests. Run the same checks locally with:

```bash
python -m unittest discover -s tests -v
```

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check API and database connectivity |
| GET | `/api/students` | Retrieve student records |
| GET | `/api/summary` | Retrieve summary metrics and course distribution |
| POST | `/api/students` | Create a record (admin key required) |
| PUT | `/api/students/{roll_no}` | Update a record (admin key required) |
| DELETE | `/api/students/{roll_no}` | Delete a record (admin key required) |

## Repository structure
```text
student-management-/
├── assets/student-management-preview.svg
├── tests/test_student_database.py
├── .github/workflows/python-tests.yml
├── api.py
├── dashboard.html
├── database.py
├── index.html
├── main.py
├── requirements.txt
├── student.py
├── studentdao.py
└── style.css
```

## Data, security and scope
- Dashboard records are fictional demonstration data, not real student information.
- The hosted API reads its admin key from a server-side environment variable.
- Public visitors can read sample records and use temporary demo CRUD.
- Permanent API writes require admin-key validation.
- The local SQLite database is created at runtime and is not committed to Git.
- This is an educational portfolio project, not a production student information system. It does not implement user accounts, role-based access, audit logging or institutional privacy controls.

## Author
**Lakshay Kumar** · [GitHub](https://github.com/lakshaykumar20054-debug)
