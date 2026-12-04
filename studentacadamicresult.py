class StudentAcademicResult:
    college_name = "ADYPU"  # class attribute

    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno


class Marks(StudentAcademicResult):
    def __init__(self, name, rollno, marks):
        super().__init__(name, rollno)
        self.marks = marks


class Subject(Marks):
    def __init__(self, name, rollno, python, multicloud, maths):
        total = python + multicloud + maths
        super().__init__(name, rollno, total)   # pass total as marks
        self.python = python
        self.multicloud = multicloud
        self.maths = maths

    def show_details(self):
        print("Name:", self.name)
        print("Roll no:", self.rollno)
        print("Python:", self.python,
              "| Multicloud:", self.multicloud,
              "| Maths:", self.maths)


class Passing(Subject):
    def display(self):
        self.show_details()
        # each subject must be above 35 to pass
        if self.python > 35 and self.multicloud > 35 and self.maths > 35:
            print("Result: Pass")
        else:
            print("Result: Fail")


student = Passing("vasudev", 16, 78, 50, 60)
student.display()                  