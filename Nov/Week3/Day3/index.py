# OOP
# Class and Object

# class Employee:
#     name = "Soumya"
#     emp_id = 1
#     salary = 50000
#     dept = "IT"

# emp1 = Employee()
# emp2 = Employee()

# print(emp1.name)
# print(emp1.emp_id)
# print(emp1.salary)
# print(emp1.dept)

# print(emp1.name)



# class Mobile:
#     def __init__(self):
#         self.price = 15000
        
#     def Ringing(self):
#         print("Mobile is ringing...")


# mobile1 = Mobile()

# print(mobile1.price)

# mobile1.Ringing()


# class Employee:
#     name = "Soumya"
#     salary = 50000

#     def _init_(self):
#         self.address = "BBSR"
#         print("Constructer1")


# emp1 = Employee()
# print(emp1.name)
# print(emp1.address)


 
class Employee:                                  #class
    def __init__(self,name,address,salary):     #Constructer
        self.name = name
        self.salary = salary
        self.address = address

    def EmployeeDetails(self):                    #Method
        print("Employee Name",self.name)
        print("Employee Salary",self.salary)
        print("Employee address",self.address)

e1 = Employee(name="Sonali",salary=50000,address="BBSR")
e2 = Employee(name="Soumya",salary=60000,address="KATAK")

# print(e1.EmployeeDetails())
e1.EmployeeDetails()
print(e2.address)


# # CONSTRUCTOR
# class Employee:
#     name = "sonali"
#     salary = 6000

#     def __init__(self):
#         self.address = "BBSR"
#         print("constructor 1")
# emp1= Employee()


# Make a class where i can create multiple object (employee) with name is change but salary will the fix also there will a method that return the name of employee and his/her salart

# {
#     name = "Rahul",
#     salary = 45000
# },
# {
#     name = "Rohit",
#     salary = 45000
# },
# {
#     name = "Raj",
#     salary = 45000
# },
# {
#     name = "Ram",
#     salary = 45000
# },
# {
#     name = "Soumya",
#     salary = 45000
# },

# Output --- My name is ___ salary is 45000



class Employee:

    def __init__(self, name):
        self.name = name
        self.salary = 45000

    def display(self):
        return f"Hii {self.name}, your salary is {self.salary}"


emp1 = Employee("sonali")
emp2 = Employee("Priya")
emp3 = Employee("Ashu")

print(emp1.display())
print(emp2.display())
print(emp3.display())

   

# Calculator with multiple methods like add,sub,mu,div also use constructor

class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    def add(self):
        return self.num1 + self.num2
    def sub(self):
        return self.num1 - self.num2
    def multi(self):
        return self.num1 * self.num2
    def div(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "Cannot divide by zero"
c1 = Calculator(20, 10)
print("Addition:", c1.add())
print("Subtraction:", c1.sub())
print("Multiplication:", c1.multi())
print("Division:", c1.div())



# Make a class for bank passbook from where a pass holder
#  user can deposit 
# user can withdraw amount
# user can view there balance


class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print("Account Holder:", self.name)
        print("Available Balance:", self.balance)
user1 = BankAccount("Sonali", 10000)

user1.deposit(2000)
user1.withdraw(1000)
user1.check_balance()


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