=====================================================
   COLLEGE ATTENDANCE MANAGEMENT SYSTEM
   Python Terminal Application
=====================================================

REQUIREMENTS:
  - Python 3.10 or higher
  - No external libraries needed (uses standard library only)

HOW TO RUN:
  python attendance_management.py

DEFAULT LOGIN:
  Username : admin
  Password : admin123

=====================================================
FEATURES:
=====================================================

[ADMIN]
  - Add / View / Delete Students
  - Add / View / Delete Subjects
  - Create Faculty & Student Login Accounts
  - Mark Attendance (Present / Absent / Leave)
  - View Attendance Reports with percentage
  - Defaulter List (below 75% attendance)
  - Date-wise Attendance View

[FACULTY]
  - Mark Attendance
  - View Reports & Defaulters
  - Date-wise Attendance

[STUDENT]
  - View own attendance summary per subject

=====================================================
DATA STORAGE:
=====================================================
All data is auto-saved in: attendance_data/ folder
  - students.json    : Student records
  - subjects.json    : Subject & faculty info
  - attendance.json  : All attendance sessions
  - users.json       : Login credentials (SHA-256 hashed)

=====================================================
WORKFLOW EXAMPLE:
=====================================================
1. Login as admin
2. Add students (option 1)
3. Add subjects (option 4)
4. Create faculty account (option 7)
5. Login as faculty → Mark attendance
6. View reports & defaulter list

=====================================================
