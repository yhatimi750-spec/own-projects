
import time

task_list = []
def add_task():
    task = input("enter a task to add :")
    task_list.append(task)
    for i , task in enumerate(task_list,start=1):
        print(f"{i}.{task}")
        print("task has been added to the list")



def display_task():
    global task_list
    if task_list:
        for i , task in enumerate(task_list,start=1):
            print(f"{i}.{task} is your task")
    else:
        print("you have no task in task_list")


def delete_task():
    global task_list
    task_delete = input("enter name of task to delete :")
    if task_delete in task_list:
        task_list.remove(task_delete)
        print("task has been deleted")
    else:
        print("you have no task in task_list")


def update_task():
    old = input("enter name of old task to update :")
    new = input("enter name of new task to update :")

    if old in task_list:
        index = task_list.index(old)
        task_list[index] = new
        print("task has been updated ")
    else:
        print("task has not been updated ")



def main():
    name = input("enter your name : ")
    age = int(input("enter your age :"))
    print(name + str(age))
    if age >= 0:
        print("valid age")
    else:
        print("invalid age")
    print("------to-do-list---------")
    print("1.add_task")
    print("2.display_task")
    print("3.delete_task")
    print("4.update_task")
    print("5.exit")

    while True:

        choice = int(input("enter your choice :"))
        if choice < 0:
            print("invalid choice")

        if choice == 1 :
            add_task()
        elif choice == 2 :
            display_task()
        elif choice == 3 :
            delete_task()
        elif choice == 4 :
            update_task()
        elif choice == 5 :
            print("exiting.........")
            time.sleep(2)
            print(f"your tasks are{task_list} ")

            add_new = input("wanna add new task yes or no : ")
            if add_new == "yes":
                continue
            else:
                print("bye")
                break










if __name__ == "__main__":
   main()
   add_task()