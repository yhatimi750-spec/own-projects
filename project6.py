import random
import time

# complete the project and then add new things

class Menu:
    user_score = 0
    computer_score = 0
    def __init__(self):
        name = input("enter your name :")
        age = input("enter your age :")
        info = name + age
        print(info)
        print(f"welcome to the game {name}")
        print("-"*20)
        print("1.start game")
        print("2.exit game")
        choice = int(input("enter your choice :"))
        if choice == 1:
            print("game is starting......")
            time.sleep(2)
          
        else:
            print("game is exiting......")
            time.sleep(2)
            print("good bye")





round = int((input("enter how many rounds do you want to play :")))


computer_score = 0
user_score = 0
max_rounds = 5
limit_rounds = 0

def start_game():
    global round
    global user_score
    global computer_score

    for i in range(round):
        computer_choice  = random.choice(["rock" ,"paper" ,"scissor"])
        user_choice = input(f"round{i+1} :enter your choice (rock, paper , scissor) :").lower()
        print(f"computer choice is {computer_choice}")
        print(f"your choice is {user_choice}")

        if user_choice == computer_choice:
            print("it's a draw")
        elif user_choice == "rock":
            if computer_choice == "scissor":
                print("you won")
                user_score += 1
            else:
              print("you loos ")
              computer_score +=1
        
        elif user_choice == "paper":
            if computer_choice == "rock":
                print("you won")
                user_score += 1
            else:
                print(" you loos")
                computer_score+=1

        elif user_choice == "scissor":
            if computer_choice == "paper":
                print("you won")
                user_score +=1
            else:
                print(" you loos")
                computer_score += 1



   
def restart_game():
    pass
        



def check_winner():
    global user_score
    global computer_score
    if user_score == computer_score:
        print|("it's a draw")
        print(f"final score is {computer_score} , {user_score}")

    if user_score > computer_score:
        print("you have won ")
        print(f"final score is {computer_score} , {user_score}")
    else:
        print("you have lost")
        print(f"final score is {computer_score} , {user_score}")





def check_for_rounds():
    global round
    global max_rounds
    global limit_rounds

    while True:
        for i in range(round):
            if i > max_rounds:
                print("invalid num of rounds")
            if i < limit_rounds:
                print("num of rounds must be greater then zero")
                break




# test the game one time again and see if thers new things to add and update       




menu = Menu()
start_game()
check_winner()
check_for_rounds
