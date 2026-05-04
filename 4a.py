# Base class
class Employee:
    def __init__(self):
        self.id = 0
        self.name = ""
        self.salary = 0.0
        self.percentage = 0.0

    def getdetails(self):
        self.id = int(input("Enter Employee ID: "))
        self.name = input("Enter Name: ")
        self.salary = float(input("Enter Salary: "))
        self.percentage = float(input("Enter Bonus Percentage: "))

    def calculate_bonus(self):
        bonus = (self.salary * self.percentage) / 100
        print("Bonus:", bonus)


# Derived class - Manager
class Manager(Employee):
    def __init__(self):
        super().__init__()
        self.department = ""
        self.team_size = 0
        self.allowance = 0.0

    def manager_details(self):
        self.department = input("Enter Department: ")
        self.team_size = int(input("Enter Team Size: "))
        self.allowance = float(input("Enter Allowance: "))

    def printManager(self):
        print("\nManager Details")
        print("ID:", self.id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Team Size:", self.team_size)
        print("Allowance:", self.allowance)
        self.calculate_bonus()


# Derived class - Developer
class Developer(Employee):
    def __init__(self):
        super().__init__()
        self.project = ""
        self.experience = 0

    def developer_details(self):
        self.project = input("Enter Project Name: ")
        self.experience = int(input("Enter Experience (years): "))

    def printDeveloper(self):
        print("\nDeveloper Details")
        print("ID:", self.id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Project:", self.project)
        print("Experience:", self.experience)
        self.calculate_bonus()


# Main Program
print("Enter Manager Details")
m = Manager()
m.getdetails()
m.manager_details()

print("\nEnter Developer Details")
d = Developer()
d.getdetails()
d.developer_details()

print("\n--- OUTPUT ---")
m.printManager()
d.printDeveloper()