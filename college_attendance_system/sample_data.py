"""
sample_data.py — Run this once to load demo data for testing.
Usage: python sample_data.py
"""
import json, os, hashlib

DATA_DIR = "attendance_data"
os.makedirs(DATA_DIR, exist_ok=True)

def h(pw): return hashlib.sha256(pw.encode()).hexdigest()

# ── Students ─────────────────────────────────────────────────
students = {
    "CS101": {"name": "Aarav Sharma",    "branch": "CSE", "semester": "3"},
    "CS102": {"name": "Priya Mehta",     "branch": "CSE", "semester": "3"},
    "CS103": {"name": "Rohan Gupta",     "branch": "CSE", "semester": "3"},
    "CS104": {"name": "Sneha Patel",     "branch": "CSE", "semester": "3"},
    "CS105": {"name": "Karan Verma",     "branch": "CSE", "semester": "3"},
    "EC201": {"name": "Divya Rao",       "branch": "ECE", "semester": "3"},
    "EC202": {"name": "Amit Joshi",      "branch": "ECE", "semester": "3"},
}

# ── Subjects ──────────────────────────────────────────────────
subjects = {
    "CS301": {"name": "Data Structures",   "faculty": "Dr. Ramesh Kumar"},
    "CS302": {"name": "Operating Systems", "faculty": "Prof. Sunita Singh"},
    "CS303": {"name": "DBMS",             "faculty": "Dr. Anita Roy"},
    "EC301": {"name": "Digital Circuits",  "faculty": "Prof. Vijay Nair"},
}

# ── Users ─────────────────────────────────────────────────────
users = {
    "admin":   {"password": h("admin123"),  "role": "admin",   "name": "Administrator"},
    "ramesh":  {"password": h("faculty123"), "role": "faculty", "name": "Dr. Ramesh Kumar"},
    "sunita":  {"password": h("faculty123"), "role": "faculty", "name": "Prof. Sunita Singh"},
    "student1":{"password": h("student123"), "role": "student", "name": "Aarav Sharma",  "roll": "CS101"},
    "student2":{"password": h("student123"), "role": "student", "name": "Priya Mehta",   "roll": "CS102"},
    "student3":{"password": h("student123"), "role": "student", "name": "Rohan Gupta",   "roll": "CS103"},
}

# ── Sample Attendance ─────────────────────────────────────────
attendance = {
    "CS301|2025-06-01": {
        "subject": "CS301", "date": "2025-06-01", "marked_by": "ramesh",
        "records": {"CS101":"P","CS102":"P","CS103":"A","CS104":"P","CS105":"L","EC201":"P","EC202":"A"}
    },
    "CS301|2025-06-03": {
        "subject": "CS301", "date": "2025-06-03", "marked_by": "ramesh",
        "records": {"CS101":"A","CS102":"P","CS103":"A","CS104":"P","CS105":"P","EC201":"P","EC202":"P"}
    },
    "CS302|2025-06-02": {
        "subject": "CS302", "date": "2025-06-02", "marked_by": "sunita",
        "records": {"CS101":"P","CS102":"A","CS103":"A","CS104":"P","CS105":"P","EC201":"A","EC202":"P"}
    },
    "CS302|2025-06-04": {
        "subject": "CS302", "date": "2025-06-04", "marked_by": "sunita",
        "records": {"CS101":"P","CS102":"P","CS103":"A","CS104":"L","CS105":"P","EC201":"P","EC202":"A"}
    },
    "CS303|2025-06-01": {
        "subject": "CS303", "date": "2025-06-01", "marked_by": "admin",
        "records": {"CS101":"P","CS102":"P","CS103":"P","CS104":"A","CS105":"A","EC201":"P","EC202":"P"}
    },
}

# ── Save ──────────────────────────────────────────────────────
def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

save(f"{DATA_DIR}/students.json",  students)
save(f"{DATA_DIR}/subjects.json",  subjects)
save(f"{DATA_DIR}/users.json",     users)
save(f"{DATA_DIR}/attendance.json",attendance)

print("✅ Sample data loaded successfully!")
print("\nLogin credentials:")
print("  Admin    → admin / admin123")
print("  Faculty  → ramesh / faculty123")
print("  Student  → student1 / student123")
