"""
attendance.py
Operations for marking and reporting student attendance.
"""

from database import get_connection
from student import get_student_by_roll


def mark_attendance(roll_number, date, status):
    """
    Marks a student's attendance for a given date ('Present' or 'Absent').
    If attendance for that date already exists, it gets updated instead of duplicated.
    Returns True on success, False if the student doesn't exist.
    """
    student = get_student_by_roll(roll_number)
    if student is None:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO attendance (student_id, date, status)
        VALUES (?, ?, ?)
        ON CONFLICT(student_id, date) DO UPDATE SET status = excluded.status
    """, (student["id"], date, status))
    conn.commit()
    conn.close()
    return True


def get_attendance_for_student(roll_number):
    """Returns all attendance records for a student, most recent first."""
    student = get_student_by_roll(roll_number)
    if student is None:
        return []

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT date, status FROM attendance WHERE student_id = ? ORDER BY date DESC",
        (student["id"],)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_attendance_percentage(roll_number):
    """Returns (present_count, total_count, percentage) for a student. Returns None if no records."""
    records = get_attendance_for_student(roll_number)
    if not records:
        return None

    total = len(records)
    present = sum(1 for r in records if r["status"] == "Present")
    percentage = round((present / total) * 100, 2)
    return present, total, percentage
