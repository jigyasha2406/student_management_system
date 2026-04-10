from models import obj
class service:

    def __init__(self):
        self.student=[]

    #get the admission
    def add_student(self,student):
        self.student.append(student)
        print(f"student added{student.name} studen added successfully")

if __name__=="__main__":
    service_obj=service()
    service_obj.add_student(obj)
