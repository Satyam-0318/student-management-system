# Student Result & Attendance Management System

A menu-driven CLI application in Python for managing student records, attendance, and academic results — backed by a persistent SQLite database.

🔗 Part of my [portfolio](https://satyam-0318.github.io)

## Features

- **Student management:** add, view, update, and delete student records (roll number, name, branch, semester)
- **Attendance tracking:** mark daily attendance as Present/Absent per student, view full history, and auto-calculate attendance percentage
- **Results management:** record subject-wise marks, view a student's full result sheet, and get an auto-calculated overall percentage and letter grade
- **Data integrity:** foreign keys with cascading deletes (deleting a student also removes their attendance/results), unique constraints on roll numbers, and duplicate-safe attendance marking (marking the same date twice updates instead of duplicating)
- **Zero external dependencies** — uses only Python's built-in `sqlite3` module

## Project Structure

```
student-management-system/
├── main.py         # CLI entry point and menus
├── database.py     # SQLite connection + table setup
├── student.py      # Student CRUD operations
├── attendance.py   # Attendance marking + reporting
├── results.py      # Results entry + grade calculation
└── README.md
```

## How to Run

**Requirements:** Python 3.7+ (no external packages needed).

```bash
git clone https://github.com/Satyam-0318/student-management-system.git
cd student-management-system
python3 main.py
```

A `school.db` SQLite file will be created automatically on first run — no manual database setup needed.

## Example Usage

```
===== STUDENT RESULT & ATTENDANCE MANAGEMENT SYSTEM =====
1. Student Management
2. Attendance Management
3. Results Management
4. Exit
Choice: 1

--- Student Management ---
1. Add student
...
```

## Grading Scale

| Percentage | Grade |
|-----------|-------|
| 90 and above | A+ |
| 80–89 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| Below 50 | F |

## Why I built this

As a CSE (AI-ML) student, I wanted hands-on practice with database-backed applications instead of just working with data in memory. This project helped me understand relational schema design (foreign keys, cascading deletes, unique constraints) and basic CRUD architecture — skills that carry directly into backend and data engineering work.

## Future Improvements

- [ ] Export results/attendance to CSV or PDF
- [ ] Add a simple GUI using Tkinter
- [ ] Support multiple subjects per semester with weighted grading
- [ ] Add login/authentication for teacher vs student views

## License

MIT License — feel free to use or build on this for learning purposes.
