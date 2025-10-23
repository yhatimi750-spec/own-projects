
# name
# pice
# quantity

class Stor:
    class Book:
        def __init__(self,name,price,author,quantity):
            self.name = name
            self.price = price
            self.author = author
            self.quantity = quantity
        def show_book_details(self):
            return f"{self.name} , {self.price} , {self.author}, {self.quantity}"

    class Juice :
        def __init__(self,name , price , quantity ):
            self.name = name
            self.price = price
            self.quantity = quantity
        def display_info(self):
            return f"{self.name} , {self.price} , {self.quantity}"


    def __init__(self,stor_name):
        self.stor_name = stor_name
        self.books = []
        self.juices = []


    def add_book(self,name , price , author,quantity):
        new_book = self.Book(name,price,author,quantity)
        self.books.append(new_book)


    def add_juice(self,name , price , quantity):
        new_juice = self.Juice(name , price , quantity)
        self.juices.append(new_juice)

    def list_of_books(self):
        return [book.show_book_details()for book in self.books]

    def list_of_juices(self):
        return [juice.display_info()for juice in self.juices]

    def total_cost(self):
        total_books = sum(book.price * book.quantity for book in self.books)
        total_juices = sum(juice.price * juice.quantity for juice in self.juices)
        return total_books + total_juices



stor1 = Stor("zoubida-stor")
stor2 = Stor("mreina fc")

stor1.add_book("john" , 20 , "zzz",quantity=1)
stor1.add_book(name="yahya",price= 30,author="xxxx",quantity=2)

stor2.add_juice(name="appel-juice",price= 20,quantity=3)

for juice in stor2.list_of_juices():
    print(juice)
for book in stor1.list_of_books():
    print(book)
print("total cost in stor1 ...:",
      stor1.total_cost())
print("total cost in stor2 ....:",
      stor2.total_cost())
cost = stor1.total_cost() + stor2.total_cost()
print("your final total cost is :")
print(cost)