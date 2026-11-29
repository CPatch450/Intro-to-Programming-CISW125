#Final Project, Freedom of Choice. Intro to Programming, Ciara Patch
    #Bologna, italy, kimi antonelli born here - not capital
    #Barcelona, spain, capital
    #Brussels, belgium, capital
    #Vienna, austria, capital and federal state
    #Oslo, norway, capital
#Here is where I got the info for the import time and sleep functions: https://realpython.com/python-sleep/

import random
import time #For the sleep (pauses) to space out dialogue

locations={ #Nested dictionaries
    "Bologna, Italy": {
        "quick facts":"Although Bologna is not the capital, it's become a huge tourist attraction thanks to its hidden canals and the University of Bologna- which is "
        "the oldest university in operation to this day and was built in 1088. It's no secret that Italians love their pasta- and it's actually believed that the creation "
        "of tagliatelle, lasagna and tortellini are tied to the city here",
        "culture":"The cultue in and around the city here has been greatly influenced by the University and focusses on fun, community, experiences and education."
        "Toursists often come to Bologna looking for a quick get away with good food but often leave with fond memories and real connections.",
        "landmarks/celebrities":"The undeniably beautiful red terracotta roofs of the buildings here stand proud and host homes to many great attractions and people."
        "Such as the youngest ever Formula 1 World Champion, Kimi Antionelli, or even the UNESCO Porticoes and the medieval Asinelli and Garisenda towers."
        },
    "Barcelona, Spain": {
        "quick facts":"Barcelona is the capital of Spain",
        "culture":"La Diada de Sant Jordi holiday celebrated on April 23",
        "landmarks/celebrities":"Barcelona is home to 9 of the UNESCO world heritage sites",
    },
    "Brussels, Belgium": {
        "quick facts":"Brussels serves as the capital of Belgium where the official languanges include French, German and Dutch. It's said that the Belgium International airport"
        "has one of the highest sales of chocolates in the world.",
        "culture":"Brussels is a very international and cultered feeling city. In a recent census, there was more than 180 nationalities listed and more than 100 languages.",
        "landmarks/celebrities":"Not many people are aware, but many famous comics have come from the Brussels area- including Tintin and The Smurfs. Beyond the comic realm however, "
        "there's still plenty to see. Like the NATO headquarters",
    },
    "Vienna, Austria": {
        "quick facts":"test vienna quick facts",
        "culture":"test vienna culture",
        "landmarks/celebrities":"test vienna landmarks",
    },
    "Oslo, Norway": {
        "quick facts":"test oslo quick facts",
        "culture":"test oslo culture",
        "landmarks/celebrities":"test oslo landmarks",
    }
           }

def travelDisplay():#Fake loop for running through dictionary and displaying all of the info inside
    print("The travel agent recommended some places that fit your timeline for your time off and sent you a digital pamphlet")
    print(f"It looks like your options are:\n    {places}")
    loop = True
    while loop == True:
        factValid = False
        pamAsk=input("Which locations pamphlet would you like to read? (1) Bologna, (2) Barcelona, (3) Brussels, (4) Vienna, (5) Oslo, (6) all: ")
        if pamAsk == "1": #Bologna
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1":
                    print(locations["Bologna, Italy"]["quick facts"])
                    factValid = True
                elif factAsk =="2":
                    print(locations["Bologna, Italy"]["culture"])
                    factValid = True
                elif factAsk =="3":
                    print(locations["Bologna, Italy"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4":
                    print(locations["Bologna, Italy"]["quick facts"], "\n", space)
                    print(locations["Bologna, Italy"]["culture"], "\n", space)
                    print(locations["Bologna, Italy"]["landmarks/celebrities"], "\n", space)
                    factValid = True
                else:
                    print("Invalid input!")
        elif pamAsk =="2": #Barcelona
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1":
                    print(locations["Barcelona, Spain"]["quick facts"])
                    factValid = True
                elif factAsk =="2":
                    print(locations["Barcelona, Spain"]["culture"])
                    factValid = True
                elif factAsk =="3":
                    print(locations["Barcelona, Spain"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4":
                    print(locations["Barcelona, Spain"]["quick facts"], "\n", space)
                    print(locations["Barcelona, Spain"]["culture"], "\n", space)
                    print(locations["Barcelona, Spain"]["landmarks/celebrities"], "\n", space)
                    factValid = True
                else:
                    print("Invalid input!")
        elif pamAsk =="3": #Brussels
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1":
                    print(locations["Brussels, Belgium"]["quick facts"])
                    factValid = True
                elif factAsk =="2":
                    print(locations["Brussels, Belgium"]["culture"])
                    factValid = True
                elif factAsk =="3":
                    print(locations["Brussels, Belgium"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4":
                    print(locations["Brussels, Belgium"]["quick facts"], "\n", space)
                    print(locations["Brussels, Belgium"]["culture"], "\n", space)
                    print(locations["Brussels, Belgium"]["landmarks/celebrities"], "\n", space)
                    factValid = True
                else:
                    print("Invalid input!")
        elif pamAsk =="4": #Vienna
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1":
                    print(locations["Vienna, Austria"]["quick facts"])
                    factValid = True
                elif factAsk =="2":
                    print(locations["Vienna, Austria"]["culture"])
                    factValid = True
                elif factAsk =="3":
                    print(locations["Vienna, Austria"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4":
                    print(locations["Vienna, Austria"]["quick facts"], "\n", space)
                    print(locations["Vienna, Austria"]["culture"], "\n", space)
                    print(locations["Vienna, Austria"]["landmarks/celebrities"], "\n", space)
                    factValid = True
                else:
                    print("Invalid input!")
        elif pamAsk =="5": #Oslo
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1":
                    print(locations["Oslo, Norway"]["quick facts"])
                    factValid = True
                elif factAsk =="2":
                    print(locations["Oslo, Norway"]["culture"])
                    factValid = True
                elif factAsk =="3":
                    print(locations["Oslo, Norway"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4":
                    print(locations["Oslo, Norway"]["quick facts"], "\n", space)
                    print(locations["Oslo, Norway"]["culture"], "\n", space)
                    print(locations["Oslo, Norway"]["landmarks/celebrities"], "\n", space)
                    factValid = True
                else:
                    print("Invalid input!")
        elif pamAsk =="6": #All locations
            while factValid == False:
                factAsk=input("Would you like to see the sections on (1) quick facts, (2) culture, (3) landmarks/celebrities or (4) all of the above? ")
                if factAsk=="1": #Quick facts
                    print(locations["Bologna, Italy"]["quick facts"])
                    print(locations["Barcelona, Spain"]["quick facts"])
                    print(locations["Brussels, Belgium"]["quick facts"])
                    print(locations["Vienna, Austria"]["quick facts"])
                    print(locations["Oslo, Norway"]["quick facts"])
                    factValid = True
                elif factAsk =="2": #Culture
                    print(locations["Vienna, Austria"]["culture"])
                    factValid = True
                elif factAsk =="3": #Landmarks/celebrities
                    print(locations["Vienna, Austria"]["landmarks/celebrities"])
                    factValid = True
                elif factAsk =="4": #Everything everything
                    print(locations["Bologna, Italy"]["quick facts"])
                    print(locations["Bologna, Italy"]["culture"])
                    print(locations["Bologna, Italy"]["landmarks/celebrities"])
                    print(space)
                    print(locations["Barcelona, Spain"]["quick facts"])
                    print(locations["Barcelona, Spain"]["culture"])
                    print(locations["Barcelona, Spain"]["landmarks/celebrities"])
                    print(space)
                    print(locations["Brussels, Belgium"]["quick facts"])
                    print(locations["Brussels, Belgium"]["culture"])
                    print(locations["Brussels, Belgium"]["landmarks/celebrities"])
                    print(space)
                    print(locations["Vienna, Austria"]["quick facts"])
                    print(locations["Vienna, Austria"]["culture"])
                    print(locations["Vienna, Austria"]["landmarks/celebrities"])
                    print(space)
                    print(locations["Oslo, Norway"]["quick facts"])
                    print(locations["Oslo, Norway"]["culture"])
                    print(locations["Oslo, Norway"]["landmarks/celebrities"])
                    factValid = True
                else:
                    print("Invalid input!")        
        else:
            print("Invalid input!")
        ask=input("Would you like to see more locations? y/n ").lower()
        if ask == "n":
            travelChoice(totalUSD)
            loop = False

def travelChoice(money):
    flight=random.randint(1785, (money - 20)) #Random cost of the flights
    travelMoney=money-flight
    print("Now that you've read up on your options, it's time to choose where to go.")
    valid = False
    while valid == False:
        choice=input("Where do you want to go? (1) Bologna, (2) Barcelona, (3) Brussels, (4) Vienna, (5) Oslo: ")
        if choice == "1":
            Bologna(money, flight, travelMoney)
            valid = True
        elif choice == "2":
            Barcelona(money, flight, travelMoney)
            valid = True
        elif choice == "3":
            Brussels(money, flight, travelMoney)
            valid = True
        elif choice == "4":
            Vienna(money, flight, travelMoney)
            valid = True
        elif choice == "5":
            Oslo(money, flight, travelMoney)
            valid = True
        else:
            print("Invalid input!")

def Bologna(money, cost, funds): #Money = starting TotalUSD, cost = flight cost, funds = travelMoney (which will be the money that is drawn from for the user choices)
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("The first thing you see upon arriving here is the local market.\nThere are stalls and stalls of countless vendors and local farmers selling their fresh produce")
    print("It costs $15, You've never seen fruit so fresh in your life")
    if funds < 15:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 15:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 15
                print(f"You have ${funds} left. The fresh fruit and veggies you bought were divine!")
                valid = True
            elif buy1 == "n":
                print("Just talking to the locals and taking in the happiness of the people around you is enough for you")
                valid = True
            else:
                print("Invalid input!") #add timeskip and 1 more choice for a more expensive souvenir, maybe switch other locations to 3 small options
            

def Barcelona(money, cost, funds):
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")

def Brussels(money, cost, funds):
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("And of course, immediately after landing you're bombarded by the heavenly smell of chocolate")
    print("There's too many shops in the airport to count and all of the displays leave your mouth watering. A quick sample pack costs $25")
    if funds < 25:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 25:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 25
                print(f"You have ${funds} left. You swear you're never going to be able to have American chocolate again!")
                valid = True
            elif buy1 == "n":
                print("You can probably find something cheaper else where anyway")
                valid = True
            else:
                print("Invalid input!")

def Vienna(money, cost, funds):
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")

def Oslo(money, cost, funds):
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")




bonus=random.randint(50,150) #Randomly generating numbers for story telling purposes
lottery=random.randint(1775,2100)
totalUSD=bonus+lottery
places=["Bologna, Italy", "Barcelona, Spain", "Brussels, Belgium", "Vienna, Austria", "Oslo, Norway"]
space="==================================================================================================="

print("It's been a long week at work... All of these weird IT outages and Microsoft problems have been taking a toll on you")
print("At least you finally have a week off to help you unwind and relax- and your boss has given you a small bonus to make up for all the stress!")
print("...")
time.sleep(1.5) #Pause for 1.5 seconds
print(f"Nice!\nIt looks like she gave you ${bonus}!")
print("And after your coworker suddenly quit without notice (which definetely helped with the stress) he slipped you a lottery ticket")
validScratch = False #Loop to ensure valid user input
while validScratch == False:
    scratch=input("Would you like to scratch the ticket (1) or keep it as a momento? (2) ")
    if scratch == "2": #Ends program early
        print("You decide to pin the lottery ticket on your bulletin board of memories and think back on the good times you shared")
        print("You then spend your nice bonus on some books, puzzles and video games to help unwind for the rest of your time off")
        break
    elif scratch == "1": #Continues program
        print("Oh. Oh my...")
        time.sleep(1.25)
        print(f"You Won! You won ${lottery}! And there's some travel agents info attached")
        print("It's definetely time for a vacation!")
        travelDisplay()
        validScratch = True
    else: #Easier to check for inputted invalid string input by keeping the input as a string and labelling 1 and 2 as strings
        print("Invalid input!")



