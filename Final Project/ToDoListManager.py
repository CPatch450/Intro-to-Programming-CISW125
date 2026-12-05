#To Do List Manager, Final Project. Intro to Programming, Ciara Patch
finalToDo=["Fake Loop", "Nested dictionary of facts", "Bologna Simulator", "Brussels Simulator", "Oslo Simulatr", "Beginning/ending story for user", 
           "Validating all user inputs", "User choice for travelling", "Making sure the time.sleep and random.randint ranges are fitting and not too big/small"]
list=[]

again = True
while again == True:
    ask=input("\nWould you like to see the to do list for the (1) Freedom of Choice Assignment, (2) create/add/view your own list, (3) delete an item from the list or (4) quit? ")
    if ask == "1":
        print("This was the basic to do list for the Freedom of Choice assignment:")
        print(finalToDo)
        n = 1
        for item in finalToDo: #Written like how a dictionary is printed to help space things
            print(f" {n}. {item}")
            n += 1 #Bullet point number
    elif ask == "2":
        if len(list) > 0:
            print(f"Your list currently looks like: ")
            n = 1
            for item in list: 
                print(f" {n}. {item}")
                n += 1
        else:
            print("Your list is currently empty")
        addAsk=input("Would you like to add to your list? y/n ")
        if addAsk == "y":
            listAdd=input("Enter what you would like to add to your to do list: ")
            list.append(listAdd)
            print(f"Your list now looks like: ")
            n = 1
            for item in list: 
                print(f" {n}. {item}")
                n += 1
    elif ask == "3":
        if len(list) == 0:
            print("You don't have any items on your list")
        else:
            delValid = False
            print(f"Your list currently looks like: ")
            n = 1
            for item in list: 
                print(f" {n}. {item}")
                n += 1
            while delValid == False: #Validating user input
                delAsk=int(input("What bullet point number would you like to delete? "))
                if delAsk > len(list):
                    print("Invalid input!")
                else:
                    delValid = True
             #Because of the 0 that counts as the first spot
            del list[(delAsk-1)]
    elif ask == "4":
        sortAsk=input("Before your list is saved, would you like to aplhabetize it? y/n ")
        if sortAsk == "y":
            list.sort()
        print("Your list currently looks like: ")
        n = 1
        for item in list: 
                print(f" {n}. {item}")
                n += 1
        print("Saving your list to the text file and exiting...")
        with open("Final Project/ToDoList.txt","w") as file: #Saving the number to the text file
            file.write(list)
        break
    else:
        print("Invalid input!")