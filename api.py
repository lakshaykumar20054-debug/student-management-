import os
import re
from contextlib import asynccontextmanager
from typing import Optional

import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

DATABASE_URL = os.environ.get("DATABASE_URL")
ADMIN_API_KEY = os.environ.get("ADMIN_API_KEY")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is required.")

def connect():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)

def init_db():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER NOT NULL CHECK (age BETWEEN 1 AND 120),
                course TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            )
        """)
        con.execute("ALTER TABLE students ALTER COLUMN age DROP NOT NULL")
        con.execute("ALTER TABLE students ALTER COLUMN course DROP NOT NULL")
        con.execute("ALTER TABLE students ALTER COLUMN email DROP NOT NULL")
        con.execute("ALTER TABLE students ALTER COLUMN phone DROP NOT NULL")
        con.execute("CREATE INDEX IF NOT EXISTS idx_students_name ON students(name)")
        con.execute("CREATE INDEX IF NOT EXISTS idx_students_course ON students(course)")

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Student Management API", version="1.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://lakshaykumar20054-debug.github.io",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "X-API-Key"],
)

class StudentIn(BaseModel):
    roll_no: str = Field(min_length=1, max_length=40)
    name: str = Field(min_length=1, max_length=120)
    age: Optional[int] = Field(default=None, ge=1, le=120)
    course: Optional[str] = Field(default=None, max_length=120)
    email: Optional[str] = Field(default=None, max_length=254)
    phone: Optional[str] = Field(default=None, max_length=20)

    @field_validator("roll_no", "name", "course", "email", "phone")
    @classmethod
    def strip_text(cls, value):
        if value is None:
            return None
        value = value.strip()
        if not value:
            return None
        return value

    @field_validator("email")
    @classmethod
    def validate_email(cls, value):
        if value is None:
            return None
        value = value.lower()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Enter a valid email address.")
        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if value is None:
            return None
        if not re.fullmatch(r"[0-9+()\-\s]{7,20}", value):
            raise ValueError("Enter a valid phone number (7–20 characters).")
        return value

def require_admin(api_key: Optional[str]):
    if not ADMIN_API_KEY or api_key != ADMIN_API_KEY:
        raise HTTPException(status_code=401, detail="Valid admin API key required.")

@app.get("/")
def root():
    return {"service": "Student Management API", "status": "online"}

@app.get("/api/health")
def health():
    try:
        with connect() as con:
            con.execute("SELECT 1")
        return {"status": "ok", "database": "connected"}
    except Exception:
        raise HTTPException(status_code=503, detail="Database connection failed.")

@app.get("/api/students")
def list_students():
    with connect() as con:
        rows = con.execute("""
            SELECT roll_no, name, age, course, email, phone, created_at
            FROM students ORDER BY created_at DESC, roll_no
        """).fetchall()
    return {"records": rows, "count": len(rows)}

@app.get("/api/summary")
def summary():
    with connect() as con:
        total = con.execute("SELECT COUNT(*) AS value FROM students").fetchone()["value"]
        courses = con.execute("SELECT COUNT(DISTINCT course) AS value FROM students").fetchone()["value"]
        average_age = con.execute("SELECT ROUND(AVG(age)::numeric, 1) AS value FROM students").fetchone()["value"]
        distribution = con.execute("""
            SELECT course, COUNT(*) AS total
            FROM students GROUP BY course ORDER BY total DESC, course
        """).fetchall()
    return {
        "total_students": total,
        "courses_represented": courses,
        "average_age": float(average_age or 0),
        "course_distribution": distribution,
    }

@app.post("/api/students", status_code=201)
def add_student(student: StudentIn, x_api_key: Optional[str] = Header(default=None)):
    require_admin(x_api_key)
    try:
        with connect() as con:
            row = con.execute("""
                INSERT INTO students (roll_no, name, age, course, email, phone)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING roll_no, name, age, course, created_at
            """, (student.roll_no, student.name, student.age, student.course,
                  student.email.lower() if student.email else None, student.phone)).fetchone()
        return row
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Roll number or email already exists.")

@app.put("/api/students/{roll_no}")
def update_student(roll_no: str, student: StudentIn, x_api_key: Optional[str] = Header(default=None)):
    require_admin(x_api_key)
    try:
        with connect() as con:
            row = con.execute("""
                UPDATE students SET name=%s, age=%s, course=%s, email=%s, phone=%s, updated_at=NOW()
                WHERE roll_no=%s RETURNING roll_no, name, age, course, created_at
            """, (student.name, student.age, student.course, student.email.lower() if student.email else None,
                  student.phone, roll_no)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Student not found.")
        return row
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="Email already exists.")

@app.delete("/api/students/{roll_no}")
def delete_student(roll_no: str, x_api_key: Optional[str] = Header(default=None)):
    require_admin(x_api_key)
    with connect() as con:
        cur = con.execute("DELETE FROM students WHERE roll_no=%s", (roll_no,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found.")
    return {"deleted": roll_no}
