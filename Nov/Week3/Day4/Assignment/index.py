# Encapsulation – Product Management

class Product:
    def __init__(self, price):
        self.__price = price

    def update_price(self, update_price):
        if update_price > 0:
            self.__price = update_price
            print("Price Updated Successfully")
        else:
            print("Invalid Price")

    def price(self):
        print(" Product Price:", self.__price)
p1 = Product(5000)
p1.price()
p1.update_price(6000)
p1.price()

#  Single Inheritance – Library

class Library:
    def library_info(self):
        print("Library Name: Central Library")
        print("Location: Bhubaneswar")
class BookSection(Library):
    def display_books(self):
        print("Available Books: Python, Java, C++")

b1 = BookSection()
b1.library_info()
b1.display_books()

# Multiple Inheritance – Smart Home

class Light:
    def light_on(self):
        print("Light is ON")

class Fan:
    def fan_on(self):
        print("Fan is ON")

class SmartHome(Light, Fan):
    def home(self):
        print(" Home is Beautiful")

s1 = SmartHome()
s1.light_on()
s1.fan_on()
s1.home()

# Multilevel Inheritance – Education

class Education:
    def education(self):
        print("Education System")

class School(Education):
    def school(self):
        print("School Name: SSVM School")

class OnlineSchool(School):
    def online_class(self):
        print("Online Classes Available")

o1 = OnlineSchool()
o1.education()
o1.school()
o1.online_class()

# Hierarchical Inheritance – Vehicles


class Vehicle:
    def vehicle(self):
        print("This is a Vehicle")

class Car(Vehicle):
    def car(self):
        print("Car has 4 Wheels")

class Bus(Vehicle):
    def bus(self):
        print("Bus is running")

class Bike(Vehicle):
    def bike(self):
        print("Bike has 2 Wheels")

c1 = Car()
c1.vehicle()
c1.car()

b1 = Bus()
b1.vehicle()
b1.bus()

bike1 = Bike()
bike1.vehicle()
bike1.bike()


#  Hybrid Inheritance – Smart Devices

class Device:
    def switch_on(self):
        print("Device is ON")

class Computer(Device):
    def computer_info(self):
        print("Computer is Working")

class Television(Device):
    def tv_info(self):
        print("Television is ON")

class SmartDevice(Computer, Television):
    def connect(self):
        print("WiFi Connected")

s1 = SmartDevice()
s1.switch_on()
s1.computer_info()
s1.tv_info()
s1.connect()

# Polymorphism – Notification System

class EmailNotification:
    def send(self):
        print("Sending Email Notification")

class SMSNotification:
    def send(self):
        print("Sending SMS Notification")

class PushNotification:
    def send(self):
        print("Sending Push Notification")

e1 = EmailNotification()
s1 = SMSNotification()
p1 = PushNotification()

e1.send()
s1.send()
p1.send()

# Abstraction – Online Booking

from abc import ABC, abstractmethod
class Booking(ABC):
    @abstractmethod
    def confirm_booking(self):
        print("Booking confirmed")

class HotelBooking(Booking):
    def confirm_booking(self):
        print("Hotel Booking Confirmed")

class FlightBooking(Booking):
    def confirm_booking(self):
        print("Flight Booking Confirmed")

h1 = HotelBooking()
f1 = FlightBooking()

h1.confirm_booking()
f1.confirm_booking()
