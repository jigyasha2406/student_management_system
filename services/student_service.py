import os
import sys 
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from database.connection import create_connection
from models.student import Student

#import sqlite3
class service:
    def create_table(self):
        conn= create_connection()
        #cursor->pointer which is used to move into the database ,which is used to execute the querirs or the sql queries
        cursor=conn.cursor()
        #here we are executing the sql query in python
        cursor.execute("""CREATE TABLE IF NOT EXISTS student(
         id integer Primary key Autoincrement,
         name TEXT,
         age INTEGER,
         course TEXT,
         email TEXT)
        """)
        conn.commit()
        conn.close()
    #insert one student into the table
    def add_student(self,student):
        conn=create_connection()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO student(name,age,course,email) values(?,?,?,?)",
                       (student.name,student.age,student.course,student.email)) 
        conn.commit()
        conn.close()
    #update student details
    def update_details(self,id,student):
        
        conn=create_connection()
        cur=conn.cursor()
        cur.execute("""
        UPDATE student
        SET name=?,age=?,course=?,email=?
        where id=?
        """,(student.name,student.age,student.course,student.email,id))
        conn.commit()
        conn.close()
    #view student
    def view_student(self):
        conn=create_connection()
        cur=conn.cursor()
        cur.execute("SELECT * FROM student")
        data=cur.fetchall()
        return data
    
    # delete student
    def delete_student(self, id):
        conn = create_connection()
        cur = conn.cursor()

        cur.execute("DELETE FROM student WHERE id = ?", (id,))

        conn.commit()
        conn.close()
    
    





if __name__=="__main__":
    obj=service()
    #obj.create_table()
    #print("Student table created successfully")
    #s=Student(1,"vishal",24,"Data SCience","vishal@gmail.com")
    #obj.add_student(s)
    #print("students details added successfully")
    data=obj.view_student()
    #print(f"the data is:{data}")
    #stu=Student(1,"Rahul",22,"bca","rahul@gmail.com")
    #obj.update_details(1,stu)
    print(data)
    #obj.delete_student(1)
    #print("student deleted successfully")
    


    


    

        

 