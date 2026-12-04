class student:
    college_name = "ADYPU" #class Attribute
    def __init__(self,name,marks):
        self.name =name
        self.marks = marks
        
    def display(self):
        print("Student Name:",self.name)
        print("student Marks:",self.marks)
            
std1 = student("shubham", 19)
std1.display()
print(std1.college_name)

std2 = student("vasudev", 20)
std2.display()
print(std2.college_name)


class Graduatestudent(student):
    def __init__(self,name,marks,age,specialization):
        super().__init__(name,marks)
        self.age = age
        self.specialization = specialization
         
    def display(self):
        print("student Age:",self.age)
        print("student Specialization:",self.specialization)
        
        
        
student = Graduatestudent("shubham", 19, 22, "GenAi and cloud computing") 
student.display()      
            
            
class ungrad(Graduatestudent):
    def __init__(self, name, marks,backlog):
        super().__init__(name, marks)
        self.backlog = backlog
        
    def display(self):
        if self.marks < 5:
            print("Ungraduated", self.backlog)


ungrad1 = ungrad("shubham", 19, 22, "GenAi and cloud computing")        