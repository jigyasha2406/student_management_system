import streamlit as st
from models.student import Student
from services.student_service import service

# Initialize service
ser = service()
ser.create_table()

st.title("🎓 Student Management System")

menu = st.sidebar.selectbox("Menu", ["Add Student", "View Students", "Delete Student","Update Student"])

# ➕ Add Student
if menu == "Add Student":
    st.subheader("Add New Student")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, step=1)
    course = st.text_input("Enter Course")
    email = st.text_input("Enter Email")

    if st.button("Add Student"):
        obj = Student(None, name, age, course, email)
        ser.add_student(obj)
        st.success("Student Added Successfully!")

# 📋 View Students
elif menu == "View Students":
    st.subheader("All Students")

    data = ser.view_student()

    if data:
        for student in data:
            st.write(student)
    else:
        st.warning("No students found")

# 🗑️ Delete Student
elif menu == "Delete Student":
    st.subheader("Delete Student")

    student_id = st.text_input("Enter Student ID")

    if st.button("Delete"):
        ser.delete_student(student_id)
        st.success("Student Deleted Successfully!")
elif menu == "Update Student":
    st.title("Update Student")

    data = ser.view_student()

    if data:
        # Show data without pandas
        for row in data:
            st.write(row)

        student_id = st.number_input("Enter Student ID", min_value=1, step=1)

        # Find selected student
        selected_student = None
        for row in data:
            if row[0] == student_id:
                selected_student = row
                break

        if selected_student:
            name = st.text_input("Name", value=selected_student[1])
            age = st.number_input("Age", value=selected_student[2])
            course = st.text_input("Course", value=selected_student[3])
            email = st.text_input("Email", value=selected_student[4])

            if st.button("Update"):
                from models.student import Student
                updated_student = Student(student_id, name, age, course, email)
                ser.update_student(updated_student)

                st.success("Student updated successfully")
        else:
            st.warning("Student not found")
    else:
        st.info("No data available")

