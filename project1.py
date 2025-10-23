


juice_price ={
    "apple-juice" : 20,
    "banana-juice" : 30,
    "orange-juice" : 25,
}

book_price = {
    "history-books": 20,
    "art-books": 30,
    "french-books": 40,
    "english-books": 60
}

total_cost = 0
purchased_books = {}
purchased_juice = {}

def buy_book():
    print("------ section of books pick up a book to buy--------")
    global total_cost
    global purchased_books
    for book,price in book_price.items():
        quantity = int(input(f"how many {book} you would like to buy  :"))
        if quantity > 0:
            purchased_books[book] = quantity
            total_cost += price * quantity

def buy_juice():
     print("------section of juice pick which juice you would lik to buy------")
     global purchased_juice
     global total_cost

     for juice, price in juice_price.items():
         quantity = int(input(f"how many {juice} you would like to buy :"))
         if quantity > 0:
             purchased_juice[juice] = quantity
             total_cost += price * quantity


def display_info():
    global purchased_books
    global purchased_juice
    global total_cost


    if purchased_books:
        print("\nthe books you bought are")
        for book , quantity in purchased_books.items():
            print(f"{book}  x  {quantity}")
        print(f"the book cost you :{total_cost}")
        print("-"*20)

    if purchased_juice:
        print("\n the juice you bought are")
        for juice , quantity in purchased_juice.items():
            print(f"{juice}  x  {quantity}")
        print(f"the juice cost you :{total_cost}")

def get_total_cost():
    global total_cost
    total_cost = total_cost + total_cost
    print("-" * 20)
    print(f"your total cost is {total_cost}")



if __name__=="__main__":
    buy_book()
    buy_juice()
    display_info()
    get_total_cost()







