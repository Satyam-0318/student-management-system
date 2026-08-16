"""
results.py
Operations for recording and reporting student subject-wise results.
"""

from database import get_connection
from student import get_student_by_roll


def add_result(roll_number, subject, marks_obtained, max_marks=100):
    """Adds a subject result for a student. Returns True on success, False if student doesn't exist."""
    student = get_student_by_roll(roll_number)
    if student is None:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO results (student_id, subject, marks_obtained, max_marks) VALUES (?, ?, ?, ?)",
        (student["id"], subject, marks_obtained, max_marks)
    )
    conn.commit()
    conn.close()
    return True


def get_results_for_student(roll_number):
    """Returns all subject results for a student."""
    student = get_student_by_roll(roll_number)
    if student is None:
        return []

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT subject, marks_obtained, max_marks FROM results WHERE student_id = ?",
        (student["id"],)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def calculate_overall_percentage(roll_number):
    """Returns (total_obtained, total_max, percentage, grade) across all subjects, or None if no results."""
    results = get_results_for_student(roll_number)
    if not results:
        return None

    total_obtained = sum(r["marks_obtained"] for r in results)
    total_max = sum(r["max_marks"] for r in results)
    percentage = round((total_obtained / total_max) * 100, 2) if total_max else 0

    grade = calculate_grade(percentage)
    return total_obtained, total_max, percentage, grade


def calculate_grade(percentage):
    """Simple grade bands based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"
