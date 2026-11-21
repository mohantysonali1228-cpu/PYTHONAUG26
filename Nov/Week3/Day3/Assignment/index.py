# Question 1 – Book Details

class Book:
    def __init__(self, book_name, author_name, price):
        self.book_name = book_name
        self.author_name = author_name
        self.price = price

    def details(self):
        print("Book Name:", self.book_name)
        print("Author Name:", self.author_name)
        print("Price:", self.price)


b1 = Book("python", "Guido van Rossum", 500)
b1.details()

# Question 2 – Rectangle

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        print("Area:", self.length * self.width)

    def perimeter(self):
        print("Perimeter:", 2 * (self.length + self.width))

r1 = Rectangle(10, 5)
r1.area()
r1.perimeter()

# Question 3 – Movie Ticket


class MovieTicket:
    def __init__(self, movie_name, ticket_price):
        self.movie_name = movie_name
        self.ticket_price = ticket_price

    def details(self):
        print("Movie Name:", self.movie_name)
        print("Ticket Price:", self.ticket_price)

    def total_price(self, quantity):
        print("Total Price:", self.ticket_price * quantity)

m1 = MovieTicket("Ramayana", 400)
m1.details()
m1.total_price(3)

# Question 4 – Electricity Bill

class ElectricityBill:
    def __init__(self, customer_name, units):
        self.customer_name = customer_name
        self.units = units

    def calculate_bill(self):
        print("Customer Name:", self.customer_name)
        print("Units:", self.units)
        print("Total Bill: ₹", self.units * 5)

e1 = ElectricityBill("Sonali", 150)
e1.calculate_bill()

# Question 5 – Shopping Cart

class ShoppingCart:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def details(self):
        print("Product Name:", self.product_name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)

    def calculate_total(self):
        total = self.price * self.quantity
        print("Total Price:", total)

        if total > 5000:
            print("Discount:", total * 10 / 100)
            print("Final Price:",  total - total * 10 / 100)

        else:
            print("No Discount")

s1 = ShoppingCart("Phone", 6000, 1)
s1.details()
s1.calculate_total()






