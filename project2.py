
class Product:
    def __init__(self,name , price , quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        return f"{self.name} , {self.price} , {self.quantity}"

class Car(Product):
    def __init__(self,name ,price ,quantity):
        super().__init__(name,price,quantity)

    def show_info(self):
        return f"{self.name} , {self.price} ,{self.quantity}"

class Truck(Product):
    def __init__(self,name ,price , quantity):
        super().__init__(name , price , quantity)

    def show_info(self):
        return f"{self.name} , {self.price} , {self.quantity}"

class Stor:
    def __init__(self,store_name):
        self.stor_name = store_name
        self.products = []
        self.num_products = 0

    def add_car(self,name , price , quantity):
        new_car = Car(name , price , quantity)
        self.products.append(new_car)
        self.num_products += 1

    def add_truck(self,name , price ,quantity):
        new_truck = Truck(name ,price  , quantity)
        self.products.append(new_truck)

    def list_of_cars(self):
        return [car.show_info()for car in self.products]
    def list_of_trucks(self):
        return [truck.show_info()for truck in self.products]






stor1 = Stor(" vogel stor")

stor1.add_car(name=" golf",price=100 ,quantity=1)

for car in stor1.list_of_cars():
    print(car)
