# Multilevel Inheritance in Python allows a class to inherit from another class, which in turn inherits from another class. 
# This creates a hierarchy of classes where each class can access the attributes and methods of its parent classes. 
# In the example below, we have two classes: `Phone` and `SmartPhone`. The `SmartPhone` class inherits from the `Phone` class, allowing it to access the attributes and methods of the `Phone` class.

class Phone:
    def __init__(self, price, brand, camera):
        self.price = price
        self.brand = brand
        self.camera = camera
        print(f"Phone class: {price}, {brand}, {camera}")

    def buy(self):
        print("Buy a phone")

class SmartPhone(Phone):
    def __init__(self, price, brand, camera, os, ram):
        super().__init__(price, brand, camera)
        self.os = os
        self.ram = ram
        print(f"Smart Phone class:  {os}, {ram} ")
        
    def buy(self):
        print("Buy a smartphone")
        super().buy()

product1 = SmartPhone(1000, "Apple", "12MP", "iOS", "4GB")
# output:
# Phone class: 1000, Apple, 12MP
# Smart Phone class:  iOS, 4GB

# -----------------Hierarchical Inheritance----------------------------------------------------

# Hierarchical Inheritance in Python allows multiple classes to inherit from a single parent class. 
# This can be useful when you want to create multiple classes that share common functionality from a single
# parent class. In the example below, we have a parent class `Phone` and two child classes `SmartPhone` and `FeaturePhone` that inherit from the `Phone` class.

class Phone:
    def __init__(self, price, brand, camera):
        self.price = price
        self.brand = brand
        self.camera = camera
        print(f"Phone class: {price}, {brand}, {camera}")

    def buy(self):
        print("Buy a phone")

class SmartPhone(Phone):
    def __init__(self, price, brand, camera, os, ram):
        super().__init__(price, brand, camera)
        self.os = os
        self.ram = ram
        print(f"Smart Phone class:  {os}, {ram} ")
        
    def buy(self):
        print("Buy a smartphone")
        super().buy()

class FeaturePhone(Phone):
    def __init__(self, price, brand, camera, battery_life):
        super().__init__(price, brand, camera)
        self.battery_life = battery_life
        print(f"Feature Phone class:  {battery_life} ")
        
    def buy(self):
        print("Buy a feature phone")
        super().buy()


product1 = SmartPhone(1000, "Apple", "12MP", "iOS", "4GB")
product2 = FeaturePhone(500, "Nokia", "5MP", "48 hours")
#output:
# Phone class: 1000, Apple, 12MP
# Smart Phone class:  iOS, 4GB
# Phone class: 500, Nokia, 5MP
# Feature Phone class:  48 hours

#------------------Multiple Inheritance----------------------------------------------------

# Multiple Inheritance in Python allows a class to inherit from more than one parent class. 
# This can be useful when you want to combine the functionality of multiple classes into a single class. 
# In the example below, we have three classes: `Phone`, `SmartPhone`, and `Product`. The `Product` class inherits from both `Phone` and `SmartPhone`, allowing it to access the attributes and methods of both parent classes.

class Phone:
    def __init__(self, price, brand, camera):
        self.price = price
        self.brand = brand
        self.camera = camera
        print(f"Phone class: {price}, {brand}, {camera}")

    def buy(self):
        print("Buy a phone")

class SmartPhone():
    def __init__(self, os, ram):
        self.os = os
        self.ram = ram
        print(f"Smart Phone class:  {os}, {ram} ")
        
    def review(self):
        print("review a smartphone")

class Product(Phone, SmartPhone):
    def __init__(self, price, brand, camera, os, ram):
        Phone.__init__(self, price, brand, camera)
        SmartPhone.__init__(self, os, ram)
        
product1 = Product(1000, "Apple", "12MP", "iOS", "4GB")
# output:
# Phone class: 1000, Apple, 12MP
# Smart Phone class:  iOS, 4GB
