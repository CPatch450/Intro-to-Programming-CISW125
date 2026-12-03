#To Do List Manager, Final Project. Intro to Programming, Ciara Patch
import time

#sleep = time.sleep(0.5)
#print(f". {sleep} . {sleep} .")

#import asyncio

#async def main():
    #print("Hello ...")
    #await asyncio.sleep(1)
    #print("... World!")

#if __name__ == "__main__":
    #asyncio.run(main())

#nested dictionary on fleshed out facts: official languages, tourist attractions, culture, food
locations={ #quick base facts that need nested
    "Bologna, Italy": "Kimi Antonelli formula 1 20 year old WDC born here - not capital. Oldest still running university (1088 University of Bologna). UNESCO Porticoes. Discovery of tortellini tied to city. Hidden canals",
    "Barcelona, Spain": "Capital of Spain, 9 UNESCO World Heritage Sites. La Diada de Sant Jordi holiday celebrated on April 23. Catalan and Spanish",
    "Brussels, Belgium": "Capital of Belgium, NATO headquarters. French and Dutch. Census says very international feel with 180+ nationalities and 100+ languages. Airport biggest chocolate sales",
    "Vienna, Austria": "Capital of Austria, population 2 mil and on Danube river. Acts as city and 1 of Austria's 9 federal states. Once the capital of Austro-Hungarian Empire. Oldest zoo (1752) and oldest ferris wheel (1897). Home of Mozart, Beethoven and Schubert",
    "Oslo, Norway": "Capital of Norway, founded around 1048 by King Harald Hardrada but had name changes in 1624 and 1925. Nicknamed Tigerstaden (Tiger City) after poem, 1 of highest electric car rates in world. 6 hours sunlight in winter, 19 hours summer"
           }

#text walking simulator, 1 or 2 user input kind of situation based on selected location like in civil war example
#remember equations for purchased items to subtract from total and conversions for local currency
#3 max purchases on some locations - on other locations maybe do 1 expensive souvenir and 1 small snack purchase
#purchase 1 done for brussels, oslo and bologna

#Bologna DONE

#Cost of flights may need adjusted to avoid large gaps in left over funds for when the text walking simulator starts/travelChoice branches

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

