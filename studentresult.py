class StudentAcademicResult:
    college_name = "ADYPU"

    def __init__(self, name, rollno, python, multicloud, maths):
        self.name = name
        self.rollno = rollno
        self.python = python
        self.multicloud = multicloud
        self.maths = maths

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll number: {self.rollno}")
        print(f"College: {self.college_name}")
        print(f"Python: {self.python}")
        print(f"Multicloud: {self.multicloud}")
        print(f"Maths: {self.maths}")

        # This example treats marks as a percentage out of 100.
        average = (self.python + self.multicloud + self.maths) / 3
        print("Pass" if average >= 35 else "Fail")


student = StudentAcademicResult("Vasudev", 16, 78, 50, 60)
student.display()