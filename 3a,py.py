# Base class
class Product:
    def __init__(self):
        self.id = 0
        self.name = ""
        self.price = 0

    def GetDetails(self):
        self.id = int(input("Enter Product ID: "))
        self.name = input("Enter Product Name: ")
        self.price = float(input("Enter Price: "))

    def add_to_cart(self):
        print(f"{self.name} added to cart successfully!")

    def display(self):
        print("\nProduct Details")
        print("ID:", self.id)
        print("Name:", self.name)
        print("Price:", self.price)


# Derived class - Electronics
class Electronics(Product):
    def __init__(self):
        super().__init__()
        self.name_of_product = ""
        self.brand = ""
        self.warranty = ""

    def GetElectronicsDetails(self):
        self.name_of_product = input("Enter Electronics Product Name: ")
        self.brand = input("Enter Brand: ")
        self.warranty = input("Enter Warranty: ")

    def display(self):   # Polymorphism (method overriding)
        super().display()
        print("Electronics Name:", self.name_of_product)
        print("Brand:", self.brand)
        print("Warranty:", self.warranty)


# Derived class - Clothing
class Clothing(Product):
    def __init__(self):
        super().__init__()
        self.type = ""
        self.size = ""
        self.color = ""

    def GetClothDetails(self):
        self.type = input("Enter Clothing Type: ")
        self.size = input("Enter Size: ")
        self.color = input("Enter Color: ")

    def display(self):   # Polymorphism (method overriding)
        super().display()
        print("Type:", self.type)
        print("Size:", self.size)
        print("Color:", self.color)


# ---- Main Program ----

cart = []

# Electronics object
print("Enter Electronics Details")
e = Electronics()
e.GetDetails()
e.GetElectronicsDetails()
e.add_to_cart()
cart.append(e)

# Clothing object
print("\nEnter Clothing Details")
c = Clothing()
c.GetDetails()
c.GetClothDetails()
c.add_to_cart()
cart.append(c)

# Display all items in cart (Polymorphism in action)
print("\n----- CART DETAILS -----")
for item in cart:
    item.display()