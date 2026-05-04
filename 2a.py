# Base class
class Vehicle:
    def __init__(self):
        self.make = ""
        self.year = 0
        self.colour = ""

    def Getdetails(self):
        self.make = input("Enter Make: ")
        self.year = int(input("Enter Year: "))
        self.colour = input("Enter Colour: ")

    def display_info(self):
        print("\nVehicle Details")
        print("Make:", self.make)
        print("Year:", self.year)
        print("Colour:", self.colour)


# Derived class - Car
class Car(Vehicle):
    def __init__(self):
        super().__init__()
        self.model = ""
        self.capacity = ""

    def GetCarDetails(self):
        self.model = input("Enter Car Model: ")
        self.capacity = input("Enter Engine Capacity: ")

    def Display_car(self):
        print("\nCar Details")
        print("Model:", self.model)
        print("Capacity:", self.capacity)


# Derived class - Bike
class Bike(Vehicle):
    def __init__(self):
        super().__init__()
        self.type = ""
        self.mileage = ""

    def GetBikeDetails(self):
        self.type = input("Enter Bike Type: ")
        self.mileage = input("Enter Mileage: ")

    def Display_bike(self):
        print("\nBike Details")
        print("Type:", self.type)
        print("Mileage:", self.mileage)


# Create objects
print("Enter Car Details")
c = Car()
c.Getdetails()
c.GetCarDetails()

print("\nEnter Bike Details")
b = Bike()
b.Getdetails()
b.GetBikeDetails()

# Display details
print("\n--- CAR INFORMATION ---")
c.display_info()
c.Display_car()

print("\n--- BIKE INFORMATION ---")
b.display_info()
b.Display_bike()