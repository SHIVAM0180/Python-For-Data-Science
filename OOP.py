#----------------- Introduction to Object Oriented Programming -----------------

# OOP stands for Object-Oriented Programming.

# Python is an object-oriented language.

# allowing you to structure your code using classes and objects for better organization and reusability.

#----------------- Classes and Objects -----------------

class Car:
    x = 10

p1 = Car()

print(p1.x)  # Output: 10

#----------------- Deleting an Attribute -----------------

class Car:
    x = 10  
    
p1 = Car()

del p1.x

print(p1.x)  # This will raise an AttributeError since x has been deleted from p1

#------------------ init__() Method -----------------

class Car:
    def __init__(self,name,model,year=2026):
        self.name = name
        self.model = model
        self.year = year
        
p1 = Car("BMW","M4")

p2 = Car("Fortuner","Legender",2023)

print("Car Name Is :",p1.name)
print("Model Name Is :",p1.model)
print("Car Year Is :",p1.year)

print("Car Name Is :",p2.name)
print("Model Name Is :",p2.model)
print("Car Year Is :",p2.year)

#------------------ self Keyword ------------------

# The self keyword is used to represent the instance of the class. It allows you to access the attributes and methods of the class in Python.

class Car:
    def __init__(self,name,model,year=2026):
        self.name = name
        self.model = model
        self.year = year
        
p1 = Car("BMW","M4")

print("Car Name Is :",p1.name)
print("Model Name Is :",p1.model)
print("Car Year Is :",p1.year)

#------------------- Object Methods -------------------

class Car:
    def __init__(self,name,model,year=2026):
        self.name = name
        self.model = model
        self.year = year
        
    def car_info(self):
        return f"Car Name: {self.name}, Model: {self.model}, Year: {self.year}"
    
p1 = Car("BMW","M4")

print(p1.car_info())  

#------------------- Object With Parameters -------------------

class Car:
    def __init__(self,name,model,year=2026):
        self.name = name
        self.model = model
        self.year = year
        
    def Addition(self,a,b):
        return a + b
    
    def multipy(self,a,b):
        return a * b
    
c1 = Car("Fortuner","Legender",2026)

print("Addition Is :",c1.Addition(5,3))

print("Multipy Is :",c1.multipy(8,5))

#-------------------- Methods Modifying Properties --------------------

class Car:
    def __init__(self,name,model,year,age):
        self.name = name
        self.model = model
        self.year = year
        self.age=age
        
    def Addition(self):
        self.age+=1
        print(f"{self.age}")

c1 = Car("Fortuner","Legender",2026,35)
print("Age Before Updating...")
print(c1.age)

print("Age After Updating...")

c1.Addition()

#------------------- __str__() Method -------------------

# print() Method Atomatically Call __str__() Method....

class Person:
    
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"Person: {self.name}, Age: {self.age}"

p1 = Person("Emil", 36)

print(p1)

#------------------- Inheritance -------------------

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def drive(self):
        return f"{self.brand} {self.model} is driving."
    
class Car(Vehicle):
    def __init__(self,brand,model,name,age):
        super().__init__(brand,model)
        self.name=name
        self.age=age
        
    def info(self):
        return f"{self.name} {self.age}"
        
c1=Car("Fortuner",2025,"Shivam",19)

print(c1.brand)
print(c1.model)
print(c1.name)
print(c1.age)

#------------------- Polymorphism -------------------

class Animal:
    def sound(self):
        return "Animal makes a sound"
    
class Dog():
    def sound(self):
        return "Dog barks"

class Cat():
    def sound(self):
        return "Cat meows"
    
animals = [Animal(), Dog(), Cat()]

for animal in animals:
    print(animal.sound())
    
#-------------------- Encapsulation -------------------

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance
    
account = BankAccount("Alice", 1000)

account.deposit(500)

account.withdraw(200)

print(f"Current balance: {account.get_balance()}")

#-------------------- End Of Oops --------------------