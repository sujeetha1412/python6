# Base class
class Department:
    def __init__(self):
        self.id = 0
        self.name = ""

    def getdeptdetails(self):
        self.id = int(input("Enter Department ID: "))
        self.name = input("Enter Department Name: ")

    def printdept(self):
        print("\nDepartment Details")
        print("ID:", self.id)
        print("Name:", self.name)


# Derived class from Department
class Course(Department):
    def __init__(self):
        super().__init__()
        self.code = ""
        self.cname = ""
        self.duration = ""

    def getcourse(self):
        self.code = input("Enter Course Code: ")
        self.cname = input("Enter Course Name: ")
        self.duration = input("Enter Course Duration: ")

    def printcourse(self):
        print("\nCourse Details")
        print("Code:", self.code)
        print("Course Name:", self.cname)
        print("Duration:", self.duration)


# Derived class from Course (multi-level)
class Student(Course):
    def __init__(self):
        super().__init__()
        self.rollno = 0
        self.sname = ""
        self.mark = 0

    def getdetails(self):
        self.rollno = int(input("Enter Roll Number: "))
        self.sname = input("Enter Student Name: ")
        self.mark = float(input("Enter Mark: "))

    def printstudent(self):
        print("\nStudent Details")
        print("Roll Number:", self.rollno)
        print("Name:", self.sname)
        print("Mark:", self.mark)


# Create object and display all details
obj = Student()

obj.getdeptdetails()
obj.getcourse()
obj.getdetails()

obj.printdept()
obj.printcourse()
obj.printstudent()