"""
main.py
Entry point for the Student Result & Attendance Management System.
A simple menu-driven CLI backed by SQLite.
"""

from database import initialize_database
import student
import attendance
import results


def student_menu():
    while True:
        print("\n--- Student Management ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Update student")
        print("4. Delete student")
        print("5. Back to main menu")
        choice = input("Choice: ").strip()

        if choice == "1":
            roll = input("Roll number: ").strip()
            name = input("Name: ").strip()
            branch = input("Branch: ").strip()
            try:
                semester = int(input("Semester: ").strip())
            except ValueError:
                print("Semester must be a number.")
                continue
            result_id = student.add_student(roll, name, branch, semester)
            if result_id:
                print(f"Student added with ID {result_id}.")
            else:
                print("Failed to add student (roll number may already exist).")

        elif choice == "2":
            students = student.get_all_students()
            if not students:
                print("No students found.")
            else:
                print(f"\n{'Roll No':<12}{'Name':<20}{'Branch':<15}{'Semester':<10}")
                print("-" * 57)
                for s in students:
                    print(f"{s['roll_number']:<12}{s['name']:<20}{s['branch']:<15}{s['semester']:<10}")

        elif choice == "3":
            roll = input("Roll number of student to update: ").strip()
            name = input("New name (leave blank to keep unchanged): ").strip()
            branch = input("New branch (leave blank to keep unchanged): ").strip()
            sem_input = input("New semester (leave blank to keep unchanged): ").strip()
            semester = int(sem_input) if sem_input else None
            updated = student.update_student(roll, name or None, branch or None, semester)
            print("Updated successfully." if updated else "Student not found.")

        elif choice == "4":
            roll = input("Roll number of student to delete: ").strip()
            confirm = input(f"Are you sure you want to delete {roll}? (y/n): ").strip().lower()
            if confirm == "y":
                deleted = student.delete_student(roll)
                print("Deleted successfully." if deleted else "Student not found.")
            else:
                print("Cancelled.")

        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def attendance_menu():
    while True:
        print("\n--- Attendance Management ---")
        print("1. Mark attendance")
        print("2. View attendance for a student")
        print("3. Back to main menu")
        choice = input("Choice: ").strip()

        if choice == "1":
            roll = input("Roll number: ").strip()
            date = input("Date (YYYY-MM-DD): ").strip()
            status = input("Status (Present/Absent): ").strip().capitalize()
            if status not in ("Present", "Absent"):
                print("Status must be 'Present' or 'Absent'.")
                continue
            success = attendance.mark_attendance(roll, date, status)
            print("Attendance marked." if success else "Student not found.")

        elif choice == "2":
            roll = input("Roll number: ").strip()
            records = attendance.get_attendance_for_student(roll)
            if not records:
                print("No attendance records found.")
            else:
                print(f"\n{'Date':<15}{'Status':<10}")
                print("-" * 25)
                for r in records:
                    print(f"{r['date']:<15}{r['status']:<10}")
                summary = attendance.get_attendance_percentage(roll)
                if summary:
                    present, total, pct = summary
                    print(f"\nAttendance: {present}/{total} days ({pct}%)")

        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def results_menu():
    while True:
        print("\n--- Results Management ---")
        print("1. Add result")
        print("2. View results for a student")
        print("3. Back to main menu")
        choice = input("Choice: ").strip()

        if choice == "1":
            roll = input("Roll number: ").strip()
            subject = input("Subject: ").strip()
            try:
                marks = float(input("Marks obtained: ").strip())
                max_marks_input = input("Max marks (default 100): ").strip()
                max_marks = float(max_marks_input) if max_marks_input else 100
            except ValueError:
                print("Marks must be numbers.")
                continue
            success = results.add_result(roll, subject, marks, max_marks)
            print("Result added." if success else "Student not found.")

        elif choice == "2":
            roll = input("Roll number: ").strip()
            records = results.get_results_for_student(roll)
            if not records:
                print("No results found.")
            else:
                print(f"\n{'Subject':<20}{'Marks':<15}")
                print("-" * 35)
                for r in records:
                    print(f"{r['subject']:<20}{str(r['marks_obtained']) + '/' + str(r['max_marks']):<15}")
                summary = results.calculate_overall_percentage(roll)
                if summary:
                    obtained, total, pct, grade = summary
                    print(f"\nOverall: {obtained}/{total} ({pct}%) — Grade: {grade}")

        elif choice == "3":
            break
        else:
            print("Invalid choice.")


def main():
    initialize_database()
    while True:
        print("\n===== STUDENT RESULT & ATTENDANCE MANAGEMENT SYSTEM =====")
        print("1. Student Management")
        print("2. Attendance Management")
        print("3. Results Management")
        print("4. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            student_menu()
        elif choice == "2":
            attendance_menu()
        elif choice == "3":
            results_menu()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
