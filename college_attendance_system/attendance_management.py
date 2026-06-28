"""
=============================================================
   COLLEGE ATTENDANCE MANAGEMENT SYSTEM
   A complete terminal-based application in Python
=============================================================
Features:
  - Admin & Student login
  - Manage students, subjects, faculty
  - Mark & update attendance
  - View attendance reports with percentage
  - Defaulter list (< 75% attendance)
  - Data persistence using JSON files
=============================================================
"""

import os
import json
import hashlib
import datetime
from collections import defaultdict

# ─────────────────────── PATHS ──────────────────────────────
DATA_DIR = "attendance_data"
STUDENTS_FILE  = os.path.join(DATA_DIR, "students.json")
SUBJECTS_FILE  = os.path.join(DATA_DIR, "subjects.json")
ATTENDANCE_FILE = os.path.join(DATA_DIR, "attendance.json")
USERS_FILE     = os.path.join(DATA_DIR, "users.json")

# ─────────────────────── HELPERS ────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def banner():
    print("=" * 60)
    print("       COLLEGE ATTENDANCE MANAGEMENT SYSTEM")
    print("=" * 60)

def pause():
    input("\n  Press Enter to continue...")

def hash_password(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()

def load_json(path: str, default):
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return default

def save_json(path: str, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def today() -> str:
    return datetime.date.today().strftime("%Y-%m-%d")

# ─────────────────────── INIT DATA ──────────────────────────
def init_data():
    """Create default data files if they don't exist."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(USERS_FILE):
        save_json(USERS_FILE, {
            "admin": {
                "password": hash_password("admin123"),
                "role": "admin",
                "name": "Administrator"
            }
        })

    if not os.path.exists(STUDENTS_FILE):
        save_json(STUDENTS_FILE, {})

    if not os.path.exists(SUBJECTS_FILE):
        save_json(SUBJECTS_FILE, {})

    if not os.path.exists(ATTENDANCE_FILE):
        save_json(ATTENDANCE_FILE, {})

# ─────────────────────── AUTH ───────────────────────────────
def login() -> dict | None:
    users = load_json(USERS_FILE, {})
    clear(); banner()
    print("\n  LOGIN")
    print("  " + "-" * 30)
    username = input("  Username: ").strip()
    password = input("  Password: ").strip()

    if username in users and users[username]["password"] == hash_password(password):
        print(f"\n  Welcome, {users[username]['name']}!")
        pause()
        return {"username": username, **users[username]}
    else:
        print("\n  ❌  Invalid credentials.")
        pause()
        return None

# ════════════════════════════════════════════════════════════
#  ADMIN FUNCTIONS
# ════════════════════════════════════════════════════════════

# ── Students ─────────────────────────────────────────────────
def add_student():
    students = load_json(STUDENTS_FILE, {})
    clear(); banner()
    print("\n  ADD STUDENT")
    print("  " + "-" * 30)
    roll = input("  Roll Number : ").strip().upper()
    if roll in students:
        print("  ❌  Student already exists.")
        pause(); return
    name    = input("  Full Name   : ").strip()
    branch  = input("  Branch      : ").strip()
    semester= input("  Semester    : ").strip()
    if not roll or not name:
        print("  ❌  Roll number and name are required.")
        pause(); return
    students[roll] = {"name": name, "branch": branch, "semester": semester}
    save_json(STUDENTS_FILE, students)
    print(f"\n  ✅  Student {name} ({roll}) added successfully.")
    pause()

def view_students():
    students = load_json(STUDENTS_FILE, {})
    clear(); banner()
    print("\n  STUDENT LIST")
    print("  " + "-" * 55)
    if not students:
        print("  No students found.")
    else:
        print(f"  {'Roll':<12} {'Name':<25} {'Branch':<12} {'Sem'}")
        print("  " + "-" * 55)
        for roll, info in sorted(students.items()):
            print(f"  {roll:<12} {info['name']:<25} {info['branch']:<12} {info['semester']}")
    pause()

def delete_student():
    students = load_json(STUDENTS_FILE, {})
    clear(); banner()
    print("\n  DELETE STUDENT")
    print("  " + "-" * 30)
    roll = input("  Roll Number to delete: ").strip().upper()
    if roll not in students:
        print("  ❌  Student not found.")
        pause(); return
    confirm = input(f"  Delete {students[roll]['name']}? (yes/no): ").strip().lower()
    if confirm == "yes":
        del students[roll]
        save_json(STUDENTS_FILE, students)
        print("  ✅  Student deleted.")
    else:
        print("  Cancelled.")
    pause()

# ── Subjects ─────────────────────────────────────────────────
def add_subject():
    subjects = load_json(SUBJECTS_FILE, {})
    clear(); banner()
    print("\n  ADD SUBJECT")
    print("  " + "-" * 30)
    code = input("  Subject Code : ").strip().upper()
    if code in subjects:
        print("  ❌  Subject already exists.")
        pause(); return
    name = input("  Subject Name : ").strip()
    faculty = input("  Faculty Name : ").strip()
    if not code or not name:
        print("  ❌  Code and name are required.")
        pause(); return
    subjects[code] = {"name": name, "faculty": faculty}
    save_json(SUBJECTS_FILE, subjects)
    print(f"\n  ✅  Subject '{name}' ({code}) added.")
    pause()

def view_subjects():
    subjects = load_json(SUBJECTS_FILE, {})
    clear(); banner()
    print("\n  SUBJECT LIST")
    print("  " + "-" * 50)
    if not subjects:
        print("  No subjects found.")
    else:
        print(f"  {'Code':<12} {'Subject Name':<25} {'Faculty'}")
        print("  " + "-" * 50)
        for code, info in sorted(subjects.items()):
            print(f"  {code:<12} {info['name']:<25} {info['faculty']}")
    pause()

def delete_subject():
    subjects = load_json(SUBJECTS_FILE, {})
    clear(); banner()
    print("\n  DELETE SUBJECT")
    print("  " + "-" * 30)
    code = input("  Subject Code to delete: ").strip().upper()
    if code not in subjects:
        print("  ❌  Subject not found.")
        pause(); return
    confirm = input(f"  Delete '{subjects[code]['name']}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        del subjects[code]
        save_json(SUBJECTS_FILE, subjects)
        print("  ✅  Subject deleted.")
    else:
        print("  Cancelled.")
    pause()

# ── Manage User Accounts ──────────────────────────────────────
def add_faculty_account():
    users = load_json(USERS_FILE, {})
    students = load_json(STUDENTS_FILE, {})
    clear(); banner()
    print("\n  ADD FACULTY / STUDENT ACCOUNT")
    print("  " + "-" * 35)
    print("  Role: 1) Faculty  2) Student")
    choice = input("  Choose: ").strip()
    role = "faculty" if choice == "1" else "student"

    username = input("  Username    : ").strip()
    if username in users:
        print("  ❌  Username already taken.")
        pause(); return
    name     = input("  Full Name   : ").strip()
    password = input("  Password    : ").strip()

    entry = {"password": hash_password(password), "role": role, "name": name}
    if role == "student":
        roll = input("  Roll Number : ").strip().upper()
        if roll not in students:
            print("  ❌  Roll number not found in student list.")
            pause(); return
        entry["roll"] = roll

    users[username] = entry
    save_json(USERS_FILE, users)
    print(f"\n  ✅  Account for '{name}' created.")
    pause()

# ════════════════════════════════════════════════════════════
#  ATTENDANCE FUNCTIONS
# ════════════════════════════════════════════════════════════

def mark_attendance(current_user: dict):
    """Mark attendance for a subject on a given date."""
    students = load_json(STUDENTS_FILE, {})
    subjects = load_json(SUBJECTS_FILE, {})
    attendance = load_json(ATTENDANCE_FILE, {})

    if not students:
        print("  ❌  No students found. Add students first.")
        pause(); return
    if not subjects:
        print("  ❌  No subjects found. Add subjects first.")
        pause(); return

    clear(); banner()
    print("\n  MARK ATTENDANCE")
    print("  " + "-" * 30)

    # Choose subject
    print("\n  Available Subjects:")
    codes = sorted(subjects.keys())
    for i, code in enumerate(codes, 1):
        print(f"    {i}. {code} - {subjects[code]['name']}")
    try:
        idx = int(input("\n  Select subject number: ").strip()) - 1
        subject_code = codes[idx]
    except (ValueError, IndexError):
        print("  ❌  Invalid selection.")
        pause(); return

    # Choose date
    date_input = input(f"  Date (YYYY-MM-DD) [default: {today()}]: ").strip()
    date = date_input if date_input else today()
    try:
        datetime.datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("  ❌  Invalid date format.")
        pause(); return

    # Check if already marked
    key = f"{subject_code}|{date}"
    if key in attendance:
        print(f"\n  ⚠️   Attendance for {subject_code} on {date} already marked.")
        overwrite = input("  Overwrite? (yes/no): ").strip().lower()
        if overwrite != "yes":
            pause(); return

    print(f"\n  Marking attendance for {subjects[subject_code]['name']} on {date}")
    print("  Enter P = Present, A = Absent, L = Leave\n")

    session = {}
    for roll, info in sorted(students.items()):
        while True:
            status = input(f"  {roll} - {info['name']:<25} [P/A/L]: ").strip().upper()
            if status in ("P", "A", "L"):
                session[roll] = status
                break
            print("  ❌  Invalid. Enter P, A, or L.")

    attendance[key] = {
        "subject": subject_code,
        "date": date,
        "marked_by": current_user["username"],
        "records": session
    }
    save_json(ATTENDANCE_FILE, attendance)
    print("\n  ✅  Attendance saved successfully.")
    pause()

def view_attendance_report():
    students  = load_json(STUDENTS_FILE, {})
    subjects  = load_json(SUBJECTS_FILE, {})
    attendance = load_json(ATTENDANCE_FILE, {})

    clear(); banner()
    print("\n  ATTENDANCE REPORT")
    print("  " + "-" * 30)

    if not attendance:
        print("  No attendance records found.")
        pause(); return

    # Choose subject
    print("\n  Available Subjects:")
    codes = sorted(subjects.keys())
    for i, code in enumerate(codes, 1):
        print(f"    {i}. {code} - {subjects[code]['name']}")
    try:
        idx = int(input("\n  Select subject (0 = All subjects): ").strip())
        filter_code = codes[idx - 1] if idx != 0 else None
    except (ValueError, IndexError):
        filter_code = None

    # Build stats: student -> subject -> {present, total}
    stats = defaultdict(lambda: defaultdict(lambda: {"P": 0, "total": 0}))

    for key, record in attendance.items():
        code = record["subject"]
        if filter_code and code != filter_code:
            continue
        for roll, status in record["records"].items():
            stats[roll][code]["total"] += 1
            if status == "P":
                stats[roll][code]["P"] += 1

    if not stats:
        print("\n  No records found for the selected subject.")
        pause(); return

    # Display
    if filter_code:
        subj_name = subjects.get(filter_code, {}).get("name", filter_code)
        print(f"\n  Subject: {filter_code} - {subj_name}")
        print(f"\n  {'Roll':<12} {'Name':<25} {'Present':>8} {'Total':>7} {'%':>8}")
        print("  " + "-" * 65)
        for roll in sorted(stats.keys()):
            name = students.get(roll, {}).get("name", "Unknown")
            p = stats[roll][filter_code]["P"]
            t = stats[roll][filter_code]["total"]
            pct = (p / t * 100) if t else 0
            flag = " ⚠️ " if pct < 75 else ""
            print(f"  {roll:<12} {name:<25} {p:>8} {t:>7} {pct:>7.1f}%{flag}")
    else:
        # All subjects summary
        all_codes = sorted({r["subject"] for r in attendance.values()})
        header = f"  {'Roll':<12} {'Name':<22}" + "".join(f" {c[:6]:>7}" for c in all_codes) + f"  {'Overall':>8}"
        print(f"\n{header}")
        print("  " + "-" * (len(header) + 5))
        for roll in sorted(stats.keys()):
            name = students.get(roll, {}).get("name", "Unknown")[:20]
            row = f"  {roll:<12} {name:<22}"
            total_p = total_t = 0
            for code in all_codes:
                p = stats[roll][code]["P"]
                t = stats[roll][code]["total"]
                pct = (p / t * 100) if t else 0
                row += f" {pct:>6.1f}%"
                total_p += p; total_t += t
            overall = (total_p / total_t * 100) if total_t else 0
            flag = " ⚠️ " if overall < 75 else ""
            row += f"  {overall:>7.1f}%{flag}"
            print(row)

    pause()

def defaulter_list():
    students   = load_json(STUDENTS_FILE, {})
    subjects   = load_json(SUBJECTS_FILE, {})
    attendance = load_json(ATTENDANCE_FILE, {})

    clear(); banner()
    print("\n  DEFAULTER LIST  (Attendance < 75%)")
    print("  " + "-" * 55)

    threshold = 75.0
    try:
        t = input(f"  Threshold % [default {threshold}]: ").strip()
        if t:
            threshold = float(t)
    except ValueError:
        pass

    # Aggregate per student per subject
    stats = defaultdict(lambda: defaultdict(lambda: {"P": 0, "total": 0}))
    for record in attendance.values():
        code = record["subject"]
        for roll, status in record["records"].items():
            stats[roll][code]["total"] += 1
            if status == "P":
                stats[roll][code]["P"] += 1

    found = False
    print(f"\n  {'Roll':<12} {'Name':<25} {'Subject':<12} {'%':>7}")
    print("  " + "-" * 58)
    for roll in sorted(stats.keys()):
        name = students.get(roll, {}).get("name", "Unknown")
        for code, data in sorted(stats[roll].items()):
            pct = (data["P"] / data["total"] * 100) if data["total"] else 0
            if pct < threshold:
                subj = subjects.get(code, {}).get("name", code)[:11]
                print(f"  {roll:<12} {name:<25} {subj:<12} {pct:>6.1f}%")
                found = True

    if not found:
        print(f"\n  ✅  No defaulters found below {threshold}%.")
    pause()

def student_attendance_summary(current_user: dict):
    """A student views their own attendance."""
    roll = current_user.get("roll")
    if not roll:
        print("  ❌  No roll number linked to this account.")
        pause(); return

    students   = load_json(STUDENTS_FILE, {})
    subjects   = load_json(SUBJECTS_FILE, {})
    attendance = load_json(ATTENDANCE_FILE, {})

    clear(); banner()
    name = students.get(roll, {}).get("name", "Unknown")
    print(f"\n  ATTENDANCE SUMMARY — {name} ({roll})")
    print("  " + "-" * 50)

    stats = defaultdict(lambda: {"P": 0, "total": 0})
    for record in attendance.values():
        code = record["subject"]
        if roll in record["records"]:
            stats[code]["total"] += 1
            if record["records"][roll] == "P":
                stats[code]["P"] += 1

    if not stats:
        print("  No attendance records found.")
        pause(); return

    print(f"\n  {'Subject':<12} {'Name':<25} {'P':>5} {'Total':>7} {'%':>8} {'Status'}")
    print("  " + "-" * 65)
    for code in sorted(stats.keys()):
        p = stats[code]["P"]
        t = stats[code]["total"]
        pct = (p / t * 100) if t else 0
        subj_name = subjects.get(code, {}).get("name", code)
        status = "✅ OK" if pct >= 75 else "⚠️  LOW"
        print(f"  {code:<12} {subj_name:<25} {p:>5} {t:>7} {pct:>7.1f}%  {status}")
    pause()

def date_wise_attendance():
    attendance = load_json(ATTENDANCE_FILE, {})
    subjects   = load_json(SUBJECTS_FILE, {})
    students   = load_json(STUDENTS_FILE, {})

    clear(); banner()
    print("\n  DATE-WISE ATTENDANCE")
    print("  " + "-" * 30)

    date = input(f"  Enter date (YYYY-MM-DD) [default: {today()}]: ").strip()
    if not date:
        date = today()

    found = False
    for key, record in sorted(attendance.items()):
        if record["date"] == date:
            code  = record["subject"]
            sname = subjects.get(code, {}).get("name", code)
            print(f"\n  Subject: {code} - {sname}")
            print(f"  {'Roll':<12} {'Name':<25} {'Status'}")
            print("  " + "-" * 45)
            for roll, status in sorted(record["records"].items()):
                name = students.get(roll, {}).get("name", "Unknown")
                label = {"P": "Present", "A": "Absent", "L": "Leave"}.get(status, status)
                print(f"  {roll:<12} {name:<25} {label}")
            found = True

    if not found:
        print(f"\n  No attendance records for {date}.")
    pause()

# ════════════════════════════════════════════════════════════
#  MENUS
# ════════════════════════════════════════════════════════════

def admin_menu(user: dict):
    while True:
        clear(); banner()
        print(f"\n  Logged in as: {user['name']} (Admin)")
        print("\n  ── STUDENT MANAGEMENT ──")
        print("  1. Add Student")
        print("  2. View All Students")
        print("  3. Delete Student")
        print("\n  ── SUBJECT MANAGEMENT ──")
        print("  4. Add Subject")
        print("  5. View All Subjects")
        print("  6. Delete Subject")
        print("\n  ── USER ACCOUNTS ──")
        print("  7. Add Faculty / Student Account")
        print("\n  ── ATTENDANCE ──")
        print("  8. Mark Attendance")
        print("  9. View Attendance Report")
        print("  10. Defaulter List")
        print("  11. Date-wise Attendance")
        print("\n  0. Logout")
        print()
        choice = input("  Select option: ").strip()

        if   choice == "1":  add_student()
        elif choice == "2":  view_students()
        elif choice == "3":  delete_student()
        elif choice == "4":  add_subject()
        elif choice == "5":  view_subjects()
        elif choice == "6":  delete_subject()
        elif choice == "7":  add_faculty_account()
        elif choice == "8":  mark_attendance(user)
        elif choice == "9":  view_attendance_report()
        elif choice == "10": defaulter_list()
        elif choice == "11": date_wise_attendance()
        elif choice == "0":  break
        else:
            print("  ❌  Invalid option.")
            pause()

def faculty_menu(user: dict):
    while True:
        clear(); banner()
        print(f"\n  Logged in as: {user['name']} (Faculty)")
        print("\n  ── ATTENDANCE ──")
        print("  1. Mark Attendance")
        print("  2. View Attendance Report")
        print("  3. Defaulter List")
        print("  4. Date-wise Attendance")
        print("\n  ── INFO ──")
        print("  5. View Students")
        print("  6. View Subjects")
        print("\n  0. Logout")
        print()
        choice = input("  Select option: ").strip()

        if   choice == "1": mark_attendance(user)
        elif choice == "2": view_attendance_report()
        elif choice == "3": defaulter_list()
        elif choice == "4": date_wise_attendance()
        elif choice == "5": view_students()
        elif choice == "6": view_subjects()
        elif choice == "0": break
        else:
            print("  ❌  Invalid option.")
            pause()

def student_menu(user: dict):
    while True:
        clear(); banner()
        print(f"\n  Logged in as: {user['name']} (Student)")
        print("\n  1. My Attendance Summary")
        print("  0. Logout")
        print()
        choice = input("  Select option: ").strip()

        if   choice == "1": student_attendance_summary(user)
        elif choice == "0": break
        else:
            print("  ❌  Invalid option.")
            pause()

# ════════════════════════════════════════════════════════════
#  MAIN
# ════════════════════════════════════════════════════════════

def main():
    init_data()
    while True:
        clear(); banner()
        print("\n  Welcome! Please login to continue.")
        print("  (Default admin — username: admin  password: admin123)\n")
        user = login()
        if user is None:
            retry = input("  Try again? (yes/no): ").strip().lower()
            if retry != "yes":
                print("\n  Goodbye!\n")
                break
            continue

        role = user.get("role", "")
        if   role == "admin":   admin_menu(user)
        elif role == "faculty":  faculty_menu(user)
        elif role == "student":  student_menu(user)
        else:
            print("  ❌  Unknown role. Contact admin.")
            pause()

    print("  Session ended.\n")

if __name__ == "__main__":
    main()
