from models.student import Student
from services.student_service import service

#creating the object of the service class
ser=service()
ser.create_table()

while True:
    print("1.press 1 to add student\n2. press 2 to view all the student\n3. press 3 to deleter the student\n4.press 4 to update the student\n5.Press 5 to exit " )
    option=int(input("enter the option"))
    if option==1:
        id=input("Enter the studrnt id")
        name=input("Enter the student name")
        age=int(input("enter the age of the student"))
        course=input("enter the course")
        email=input("enter the email")

        obj=Student(id,name,age,course,email)
        ser.add_student(obj)
        print("the student added succesfully")
    elif option==2:
        data=ser.view_student()
        print(data)
    elif option == 3:
        id = input("Enter ID of student to delete: ")
        ser.delete_student(id)
        print(" Student deleted successfully")
    elif option == 4:
        id = input("Enter ID of student to update: ")

        print("Enter new details:")
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")
        email = input("Enter new email: ")

        obj = Student(id, name, age, course, email)
        ser.update_details(obj)

        print(" Student updated successfully")
    elif option == 5:
        print("Exiting...")
        break

    else:
        print("Please enter a valid option")
    break
