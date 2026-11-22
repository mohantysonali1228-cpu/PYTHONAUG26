# OOPS CONCEPT
# 4 method

# Encapsulation
# Inheritance
        # 5 types of inheritance.
        # Single Inheritance
        # Multiple Inheritance
        # Multilevel Inheritance
        # Hierarchical Inheritance
        # Hybrid Inheritance
# Polymorphism
# Abstraction


#OOPS Concept
#1.Encapsulation
#Everything wrap inside the class data , attribute, methods, constructor
class BankPassbook: 
    bankName = "SBI"
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        
u1 = BankPassbook("Pratikshya", 2000)

#2.Inheritance 
# It allows one class to acquire attribute and methods on another cladd
#Single Inheritance
class Vehicle:
    color = "White"
    
    def start(self):
        print("Vehicle started")
        
    def stop(self):
        print("Vehicle stoped")
        
class Bus(Vehicle):                   #Child class
    def drive(self):
        print("Bus is moving")
    
b1 = Bus()
b1.start()
print(b1.color)


#Multiple Inheritance
class Camera:
    def take_pic(self):
        print("Taking Photos")
        
class GPS:
    def tracking_location(self):
        print("Tracking location")
        
class SmarterDevices(Camera,GPS):   #child
    def connect(self):
        print("Devices connected")
        
# sd = SmarterDevices()
# sd.take_pic()
# sd.tracking_location()
# sd.connect()



#Multilevel Inheritance   #Parent->1st child->2nd Child...
class Vehicle:                            #Parent
    
    def start(self):
        print("Vehicle started")
    
class Car(Vehicle):                       #1st child
    def drive(self):
        print("Car is moving")
        
class ElectricCar(Car):                   #2nd Child 
    def charge(self):
        print("Car is charging...")
        
c1 = Car()
c1.charge()


#Heirchical Inheritance(1 parent, multiple child)
class Animal():                 #parent
    def eat(self):
        pass
    
class Dog(Animal):              #child
    def legs(self):
        print("Dog has four legs")
        
class Cat(Animal):              #child
    def sound(self):
        pass
    
class Cow(Animal):              #child
    def sound(self):
        pass

# Hybrid inheritance  (combination of 2 or more...)
class Vehicle:
    def start (self):
        print("Vehicle start")
class Car(Vehicle):
    def drive(self):
        print("car is moving")
class Bike(Vehicle):
    def ride(self):
        print("bike is riding")

class HybridCar(Car,Bike):
    def hyfunc(self):
        print("Hybrid car with both car and bike functionalities...")   




# Abstraction
# Hidding something

from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        # common functionality that ever child must implement
        pass
class Car(Vehicle):
    def start(self):
        # implementing  the require functonality with common
        print("Car starting")    
class Electricalcar (Vehicle):
    def start (self):
        # implement the require functonality with common
        print("Electrical vehicle start...")



# Classes and Objects
class Car:    
	brand = "Toyota"
	color = "Black"    
	price = 1500000
	
# Creating objects

car1 = Car()
car2 = Car()
print(car1.brand)
print(car1.color)
print(car1.price)
print(car2.brand)

# Another example

class Laptop:
    brand = "Dell"
    ram = "16GB"
    price = 60000

laptop1 = Laptop()

print(laptop1.brand)
print(laptop1.ram)
print(laptop1.price)

# Methods
class Car:
    brand = "BMW"
    def start(self):
            print("Car is starting")
    def stop(self):
            print("Car is stopping")

c1 = Car()
c1.start()
c1.stop()

# Example 2: Restaurant
class Restaurant:

    def order_food(self):
        print("Food ordered successfully")

    def prepare_food(self):
        print("Preparing food")

    def serve_food(self):
        print("Food served")


r1 = Restaurant()

r1.order_food()
r1.prepare_food()
r1.serve_food()


class Laptop:

    brand = "HP"

    def display(self):
        print("Laptop Brand:", self.brand)


l1 = Laptop()
l1.display()

#  Constructor
class Product:

    def __init__(self):
        print("Product object created")


p1 = Product()
p2 = Product()

# Constructor with Parameters
class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print("Product:", self.name)
        print("Price:", self.price)


p1 = Product("Keyboard", 1500)
p2 = Product("Mouse", 800)

p1.display()
p2.display()


# Constructor with Default Parameters
class Course:

    def __init__(self, course_name, duration=3):
        self.course_name = course_name
        self.duration = duration

    def display(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration, "months")


c1 = Course("Python", 6)
c2 = Course("Django")

c1.display()
c2.display()

class Demo:

    def __init__(self):
        print("First constructor")

    def __init__(self):
        print("Second constructor")


d1 = Demo()

# Calculator

class Calculator:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print("Addition:", self.a + self.b)

    def subtract(self):
        print("Subtraction:", self.a - self.b)

    def multiply(self):
        print("Multiplication:", self.a * self.b)

    def divide(self):
        if self.b != 0:
            print("Division:", self.a / self.b)
        else:
            print("Cannot divide by zero")


calc = Calculator(50, 10)

calc.add()
calc.subtract()
calc.multiply()
calc.divide()


# Bank Account
class BankAccount:

    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Account Holder:", self.holder_name)
        print("Available Balance:", self.balance)


account1 = BankAccount("Rahul", 5000)

account1.deposit(2000)
account1.withdraw(1000)
account1.display_balance()