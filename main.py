from models.student import Student
from services.student_service import service

#creating the object of the service class
ser=service()
ser.create_table()

while True:
    print("1.press 1 to add student\n2. press 2 to view all the student\n3. press 3 to update the student\n4.press 4 to exit " )
    option=int(input("enter the option"))
    if option==1:
        #id=input("Enter the studrnt id")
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
    elif option==3:
        id=(input("enter the id of the student"))
        ser.delete_student(id)
        print("the student deleted succesfully")
    else:
        print("please enter the valid input")
    break
