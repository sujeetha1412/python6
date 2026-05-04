# Base class
class Student:
    def __init__(self):
        self.name = ""
        self.roll_no = 0
        self.testMark = 0

    def getdetails(self):
        self.name = input("Enter Name: ")
        self.roll_no = int(input("Enter Roll Number: "))
        self.testMark = float(input("Enter Test Mark: "))

    def total_marks(self):
        return self.testMark

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Test Mark:", self.testMark)


# Literary Student
class Literary_Student(Student):
    def __init__(self):
        super().__init__()
        self.literary_marks = 0

    def get_literary(self):
        self.literary_marks = float(input("Enter Literary Marks: "))

    def total_marks(self):
        return self.testMark + self.literary_marks

    def display(self):
        super().display()
        print("Literary Marks:", self.literary_marks)


# Sports Student
class Sports_Student(Student):
    def __init__(self):
        super().__init__()
        self.sports_marks = 0

    def get_sports(self):
        self.sports_marks = float(input("Enter Sports Marks: "))

    def total_marks(self):
        return self.testMark + self.sports_marks

    def display(self):
        super().display()
        print("Sports Marks:", self.sports_marks)


# Multiple Inheritance
class Lit_Sport_Student(Literary_Student, Sports_Student):
    def __init__(self):
        super().__init__()

    def total_marks(self):
        return self.testMark + self.literary_marks + self.sports_marks

    def display(self):
        super().display()
        print("Sports Marks:", self.sports_marks)


# Main Program
print("Enter Student Details")
obj = Lit_Sport_Student()

obj.getdetails()
obj.get_literary()
obj.get_sports()

print("\n--- OUTPUT ---")
obj.display()

print("Total Marks:", obj.total_marks())