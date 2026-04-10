# 📚 Student Management System (Python + SQLite + Streamlit)

## 🚀 Overview

This is a simple Student Management System built using **Python**, **SQLite**, and **Streamlit**.
It allows users to perform basic CRUD operations through both:

* 🖥️ **CLI (Command Line Interface)**
* 🌐 **Web UI (Streamlit Interface)**

### Features include:

➕ Add Student
📋 View Students
✏️ Update Student
🗑️ Delete Student

This project is beginner-friendly and helps in understanding database connectivity and building interactive web apps using Python.

---

## 🛠️ Technologies Used

* Python 🐍
* SQLite 🗄️
* Streamlit 🌐

---

## 📂 Project Structure

```
mini project/
│
├── app.py                  # Streamlit UI
├── main.py                 # CLI-based program
│
├── models/
│   └── student.py          # Student class
│
├── services/
│   └── student_service.py  # Database operations
│
├── database/
│   └── connection.py       # SQLite connection
│
└── student.db              # Database file
```

---

## ⚙️ Features

### ✅ Add Student

* Enter name, age, course, and email
* Data is stored in SQLite database

### ✅ View Students

* Displays all student records

### ✅ Update Student

* Update student details using ID
* Available in both CLI and Streamlit UI

### ✅ Delete Student

* Deletes a student using ID

### 🌐 Streamlit UI

* Interactive web interface
* Sidebar-based navigation
* Form-based input system
* Real-time updates

---

## 🧠 How It Works

### CLI Version (`main.py`)

Program starts with a menu:

1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Exit

User selects an option → corresponding database operation is performed

---

### 🌐 Streamlit Version (`app.py`)

* Sidebar menu for navigation
* Separate sections for:

  * Add Student
  * View Students
  * Update Student
  * Delete Student
* User interacts through forms instead of terminal

---

## ▶️ How to Run

### 🔹 Run CLI Version

```bash
python main.py
```

### 🔹 Run Streamlit Web App

```bash
streamlit run app.py
```

---

## 🗄️ Database Details

* **Database Name:** student.db
* **Table Name:** students

### Table Structure:

```
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
age INTEGER,
course TEXT,
email TEXT
```

---

## ⚠️ Important Notes

* ID is auto-incremented (no need to enter manually)
* Even after deleting records, ID continues increasing (normal behavior)

---

## 🚀 Future Improvements

🔍 Search Student by ID
🎨 Improve UI design
🔐 Add authentication system
📊 Add analytics dashboard

---

## 🙌 Learning Outcomes

* Understanding Python + SQLite integration
* Writing CRUD operations
* Structuring a real-world project
* Building a web interface using Streamlit

---
