"""
student.py
CRUD operations for student records.
"""

from database import get_connection


def add_student(roll_number, name, branch, semester):
    """Adds a new student. Returns the new student's id, or None if roll number already exists."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (roll_number, name, branch, semester) VALUES (?, ?, ?, ?)",
            (roll_number, name, branch, semester)
        )
        conn.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Error adding student: {e}")
        return None
    finally:
        conn.close()


def get_all_students():
    """Returns a list of all students."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY roll_number")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_student_by_roll(roll_number):
    """Returns a single student row matching the roll number, or None."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE roll_number = ?", (roll_number,))
    row = cursor.fetchone()
    conn.close()
    return row


def update_student(roll_number, name=None, branch=None, semester=None):
    """Updates only the fields provided (leaves others unchanged). Returns True if a row was updated."""
    student = get_student_by_roll(roll_number)
    if student is None:
        return False

    new_name = name if name else student["name"]
    new_branch = branch if branch else student["branch"]
    new_semester = semester if semester else student["semester"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students SET name = ?, branch = ?, semester = ? WHERE roll_number = ?",
        (new_name, new_branch, new_semester, roll_number)
    )
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    return updated


def delete_student(roll_number):
    """Deletes a student by roll number (and their attendance/results, via cascade). Returns True if deleted."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE roll_number = ?", (roll_number,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted
