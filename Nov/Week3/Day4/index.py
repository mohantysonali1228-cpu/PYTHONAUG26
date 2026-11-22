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



# 1. Encapsulation
class Product:

    def __init__(self, price):
        self.__price = price

    def update_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print("Price updated successfully")

    def display_price(self):
        print("Product Price:", self.__price)


p1 = Product(5000)

p1.update_price(6000)
p1.display_price()

# ATM PIN
class ATM:

    def __init__(self, pin):
        self.__pin = pin

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("PIN changed successfully")
        else:
            print("Incorrect old PIN")

    def verify_pin(self, pin):
        if pin == self.__pin:
            print("Access granted")
        else:
            print("Invalid PIN")


atm = ATM(1234)

atm.verify_pin(1234)
atm.change_pin(1234, 5678)
atm.verify_pin(5678)


# 2. Inheritance

class Machine:

    def power_on(self):
        print("Machine is ON")

    def power_off(self):
        print("Machine is OFF")


class Printer(Machine):

    def print_document(self):
        print("Printing document")


p1 = Printer()

p1.power_on()
p1.print_document()
p1.power_off()

# Types of Inheritance
# A. Single Inheritance
class Bird:

    def fly(self):
        print("Bird can fly")


class Parrot(Bird):

    def speak(self):
        print("Parrot can speak")


p = Parrot()

p.fly()
p.speak()

# B. Multiple Inheritance
class MusicPlayer:

    def play_music(self):
        print("Playing music")


class VideoPlayer:

    def play_video(self):
        print("Playing video")


class EntertainmentDevice(MusicPlayer, VideoPlayer):

    def connect(self):
        print("Device connected")


device = EntertainmentDevice()

device.play_music()
device.play_video()
device.connect()

# C. Multilevel Inheritance
class ElectronicDevice:

    def switch_on(self):
        print("Device switched ON")


class Computer(ElectronicDevice):

    def process_data(self):
        print("Computer is processing data")


class GamingComputer(Computer):

    def play_game(self):
        print("Playing game")


pc = GamingComputer()

pc.switch_on()
pc.process_data()
pc.play_game()

# D. Hierarchical Inheritance
class Shape:

    def display(self):
        print("This is a shape")


class Circle(Shape):

    def draw_circle(self):
        print("Drawing Circle")


class Rectangle(Shape):

    def draw_rectangle(self):
        print("Drawing Rectangle")


c = Circle()
r = Rectangle()

c.display()
c.draw_circle()

r.display()
r.draw_rectangle()

# E. Hybrid Inheritance

class Device:

    def switch_on(self):
        print("Device switched ON")


class Computer(Device):

    def process(self):
        print("Computer processing")


class Television(Device):

    def display_video(self):
        print("Displaying video")


class SmartTV(Computer, Television):

    def connect_internet(self):
        print("Connected to internet")


tv = SmartTV()

tv.switch_on()
tv.process()
tv.display_video()
tv.connect_internet()

# Polymorphism


class Circle:

    def area(self):
        print("Area of Circle = 3.14 * r * r")


class Rectangle:

    def area(self):
        print("Area of Rectangle = length * width")


class Triangle:

    def area(self):
        print("Area of Triangle = 0.5 * base * height")


c = Circle()
r = Rectangle()
t = Triangle()

c.area()
r.area()
t.area()

#  Payment System
class CashPayment:

    def pay(self):
        print("Payment made using cash")


class UPIPayment:

    def pay(self):
        print("Payment made using UPI")


class CardPayment:

    def pay(self):
        print("Payment made using card")


payments = [CashPayment(), UPIPayment(), CardPayment()]

for payment in payments:
    payment.pay()



# Method Overriding
class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


d = Dog()
c = Cat()

d.sound()
c.sound()    

# Abstraction
# Restaurant Ordering System

from abc import ABC, abstractmethod


class Restaurant(ABC):

    @abstractmethod
    def prepare_food(self):
        pass


class PizzaRestaurant(Restaurant):

    def prepare_food(self):
        print("Preparing Pizza")


class BurgerRestaurant(Restaurant):

    def prepare_food(self):
        print("Preparing Burger")


pizza = PizzaRestaurant()
burger = BurgerRestaurant()

pizza.prepare_food()
burger.prepare_food()

# Shape
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        print("Rectangle Area:", self.length * self.width)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        print("Circle Area:", 3.14 * self.radius * self.radius)


r = Rectangle(10, 5)
c = Circle(7)

r.calculate_area()
c.calculate_area()