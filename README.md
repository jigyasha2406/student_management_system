📚 Student Management System (Python + SQLite)
🚀 Overview

This is a simple Student Management System built using Python and SQLite.
It allows users to perform basic CRUD operations:

➕ Add Student
📋 View Students
✏️ Update Student (you can extend)
🗑️ Delete Student

This project is beginner-friendly and helps in understanding database connectivity with Python.

🛠️ Technologies Used
Python 🐍
SQLite 🗄️
📂 Project Structure
mini project/
│
├── main.py                  # Main program (menu-driven)
├── models/
│   └── student.py           # Student class
├── services/
│   └── student_service.py   # Database operations
├── database/
│   └── connection.py        # SQLite connection
└── student.db               # Database file

⚙️ Features
✅ Add Student
Enter name, age, course, and email
Data is stored in SQLite database
✅ View Students
Displays all student records
✅ Delete Student
Deletes a student using ID
🔄 Update Student (Optional Improvement)
Can be added to update student details
🧠 How It Works
Program starts with a menu:
1. Add Student
2. View Students
3. Delete Student
4. Exit

User selects an option
համապատասխան database operation is performed
▶️ How to Run
Step 1: Clone or Download Project
Step 2: Open Terminal in Project Folder
Step 3: Run the Program
python main.py

🗄️ Database Details
Database Name: student.db
Table Name: students
Table Structure:
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
course TEXT,
email TEXT

⚠️ Important Notes
ID is auto-incremented (you don’t need to enter it manually)
Even after deleting records, ID will continue increasing (this is normal behavior)
🚀 Future Improvements
✏️ Add Update Functionality
🔍 Search Student by ID
🎨 Build GUI (Tkinter / React)
🌐 Convert into Web App (Node.js + React)
🙌 Learning Outcomes
Understanding Python + SQLite integration
Writing CRUD operations
Structuring a real-world project
