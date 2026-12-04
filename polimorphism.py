class student:
    college_name = "ADYPU" #class Attribute
    def __init__(self,name,marks):
        self.name =name
        self.marks = marks
        
    def display(self):
        print("Student Name:",self.name)
        print("student Marks:",self.marks)
            



class Graduatestudent(student):
    def __init__(self,name,marks,age,specialization):
        super().__init__(name,marks)
        self.age = age
        self.specialization = specialization
         
    def display(self):
         print(f"Name:"{self.name},"Marks:"{self.marks},"Age:"{self.age},"specialization:"{self.specailization})
        
        
    class Ungrad(student):
     def __init__(self, name, marks, backlog):
        super().__init__(name, marks)
        self.backlog = backlog
    def display(self):
        if self.marks >= 50:
            print("Pass")
        elif self.marks < 50:
            print("Fail")
        else:
            print("invalied marks:")    
        std1= Ungrad("shubham",87,19,"genai","no")
        std1.display() 

        
        
        
     
            
            
