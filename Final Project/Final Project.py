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
        "quick facts":"Although Bologna is not the capital, it's become a huge tourist attraction thanks to its hidden canals and the University of Bologna- which is \n"
        "the oldest university in operation to this day and was built in 1088. It's no secret that Italians love their pasta- and it's actually believed that the creation \n"
        "of tagliatelle, lasagna and tortellini are tied to the city here",
        "culture":"The cultue in and around the city here has been greatly influenced by the University and focusses on fun, community, experiences and education. \n"
        "Toursists often come to Bologna looking for a quick get away with good food but often leave with fond memories and real connections.",
        "landmarks/celebrities":"The undeniably beautiful red terracotta roofs of the buildings here stand proud and host homes to many great attractions and people. \n"
        "Such as the youngest ever Formula 1 World Champion, Kimi Antionelli, or even the UNESCO Porticoes and the medieval Asinelli and Garisenda towers."
        },
    "Barcelona, Spain": {
        "quick facts":"When people think of facts about Barcelona they jump to it being the capital or the famous manmade beaches they made for the 1992 olympics,\n"
        "but not many people know that its the only city to ever receive the Royal Gold Medal for architecture\n"
        "from the Royal Institute of British Architects, which was awarded in 1999",
        "culture":"An important part of the culture here is the holidau, La Diada de Sant Jordi, which is celebrated on April 23. The holiday is named after Saint Jordi\n"
        "and follows a legend about him slaying a dragon, where after the roses bloom from the dragon's blood.\n"
        "The holiday is really wholesome and important to the people of Barcelona and acts almost like a 2nd valentines day."
        "During the holiday people exchange books, roses",
        "landmarks/celebrities":"Barcelona is home to 9 of the UNESCO world heritage sites! The sites here are: Park Güell, Palau Güell, Casa Milà, Casa Vicens, Sagrada Família \n"
        "Casa Batlló, Crypt of Colònia Güell, Palau de la Música Catalana and Hospital de Sant Pau. There's an endless amount of history to see in Barcelona.",
    },
    "Brussels, Belgium": {
        "quick facts":"Brussels serves as the capital of Belgium where the official languanges include French, German and Dutch. It's said that the Belgium International airport \n"
        "has one of the highest sales of chocolates in the world.",
        "culture":"Brussels is a very international and cultered feeling city with an ever accepting and loving community full of neighbors. In a recent census, there was more than \n"
        "180 nationalities listed and more than 100 languages.",
        "landmarks/celebrities":"Not many people are aware, but many famous comics have come from the Brussels area- including Tintin and The Smurfs. Beyond the comic realm however, \n"
        "there's still plenty to see. Like the NATO headquarters, the Mont Des Arts or even the Atonium",
    },
    "Vienna, Austria": {
        "quick facts":"Vienna has lots of unique and odd tid bits hidden in history: such as the accidental creation of the snowglobe by a mechanic named Erwin Perzy- who was actually\n"
        "trying to brighten surgical lamps. Or the fact that Vienna drove on the left side of the road before completing changing laws and infrastructure\n"
        "in 1938 to drive on the right side of the road",
        "culture":"Vienna has a huge coffeehouse culture. The cultural significance surounding coffehouses is so strong that it was even recognized by UNESCO as a part of\n"
        "Austrians Intangible Heritage. There's also a huge importance placed on the over 450 formal balls that happy around the city annually",
        "landmarks/celebrities":"Vienna is famous for many different brilliant minds, such as Mozart, Beethoven, Schubert and even Sigmund Freud. But not many know\n "
        "about some of the odder landmarks held here, such as the worldest oldest running zoo, Tiergarten Schönbrunn, or the worlds\n"
        "oldest ferris wheel, the Wiener Riesenrad.",
    },
    "Oslo, Norway": {
        "quick facts":"Norway has 2 official spoken languages: Norweigan and Sámi. But the country has 3 official written languages: Bokmål, Nynorsk, and Sámi.\n"
        "Both Bokmål and Nynorsk act as different written dialects for Norweigan with most of the population writing in\n"
        "Bokmål (which came from Danish influence) and a small percentage in rural areas writing in Nynorsk (which has western traditional Norweigan influence)",
        "culture":"Oslo was named the European Green Capital for 2019 based on its beautiful forests and beaches. The people in Oslo take\n"
        "great pride in the surrounding nature and even though the 19 hours of summer Sun drop to 6 hours in the winter- they take good care\n"
        "of the nature around and try to live in balance with it",
        "landmarks/celebrities":"Oslo is full of beautiful landmarks that compliment the nature surrounding it, like Vigeland Park. But if you want something\n"
        "indoors, there's also the Oslo Opera House with it's famous white marble roof and the 14th century medieval Akershus Fortress",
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
            leftOver = Bologna(flight, travelMoney)
            valid = True
        elif choice == "2":
            leftOver = Barcelona(flight, travelMoney)
            valid = True
        elif choice == "3":
            leftOver = Brussels(flight, travelMoney)
            valid = True
        elif choice == "4":
            leftOver = Vienna(flight, travelMoney)
            valid = True
        elif choice == "5":
            leftOver = Oslo(flight, travelMoney)
            valid = True
        else:
            print("Invalid input!")
    print("Knowing you have to leave puts a small damper on your mood, but at least you were able to enjoy your time off work!")
    if leftOver > 0:
        print(f"And you still have ${leftOver} left!")

def Bologna(cost, funds): #Cost = flight cost, funds = travelMoney (which will be the money that is drawn from for the user choices)
    print(space)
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
    time.sleep(0.5)
    print("After exploring more and talking to some of the locals, you decide you have to visit the famed University of Bologna as your last activity before you leave")
    print("While visiting the legnedary univerisity's bookshop you find an amazing book right up your alley that piques your interest and a warm hoodie. The total is $60")
    if funds < 50:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 50:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 50
                print(f"You have ${funds} left. You're so happy with your souvenirs! Definetely worth the money")
                valid = True
            elif buy1 == "n":
                print("Just roaming the halls and the free post cards will make do")
                valid = True
            else:
                print("Invalid input!")
    leftOver = funds
    return leftOver     

def Barcelona(cost, funds):
    print(space)
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("While exploring the city, you run into an agency running guided bus tours of the city going through the UNESCO sites")
    print("The complete tour package costs only $40 and covers so much! It'd be a shame to lose out on so much while you're in the city.")
    if funds < 40:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 40:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase tickets? y/n ").lower()
            if buy1 == "y":
                funds = funds - 40
                print(f"You have ${funds} left. The tour was mind opening and you learned so much about Spain's history!")
                valid = True
            elif buy1 == "n":
                print("You can read up about the UNESCO sites online for free")
                valid = True
            else:
                print("Invalid input!")
    time.sleep(0.5)
    print("While deciding on whether or not to partake in one of the tours, a bookshop across the street had caught your eye")
    print("Now that you're at the end of your trip, you really can't bear to go home without at least stopping in and browsing")
    print("Some interesting books about Spain's legends, such as Saint Jordi's dragon slaying, catch your eye. Your haul costs $15")
    if funds < 15:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 15:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase everything? y/n ").lower()
            if buy1 == "y":
                funds = funds - 15
                print(f"You have ${funds} left. The books will definetely be an interesting read on the flight back!")
                valid = True
            elif buy1 == "n":
                print("You could read up online for free and save some luggage space anyway")
                valid = True
            else:
                print("Invalid input!")
    leftOver = funds
    return leftOver

def Brussels(cost, funds):
    print(space)
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("And of course, immediately after landing you're bombarded by the heavenly smell of chocolate")
    print("There's too many shops in the airport to count and all of the displays leave your mouth watering. A quick sample pack costs $25")
    if funds < 20:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 20:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 20
                print(f"You have ${funds} left. You swear you're never going to be able to have American chocolate again!")
                valid = True
            elif buy1 == "n":
                print("You can probably find something cheaper else where anyway")
                valid = True
            else:
                print("Invalid input!")
    time.sleep(0.5)
    print("While out wandering between markets one last time before you leave, you run into someone offering lessons in speaking and writing Norweigan")
    print("They explain how Norweigan has different written dialects and how they teach Bokmål writing. Some quick lessons and a book costs $30")
    if funds < 30:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 30:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to do it? y/n ").lower()
            if buy1 == "y":
                funds = funds - 30
                print(f"You have ${funds} left. You learned a lot and promise to work in the book everyday... at least until you forget it exists")
                valid = True
            elif buy1 == "n":
                print("You can probably find something cheaper else where anyway or even online if you really wanted")
                valid = True
            else:
                print("Invalid input!")
    leftOver = funds
    return leftOver

def Vienna(cost, funds):
    print(space)
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("The only downside to the flight is the jet lag that hits you like a truck. You decide you immediately need caffeine after checking into your hotel")
    print("Lucky for you, there's a cute coffeehouse just across the street from the hotel! It looks like a a warm pastry named Topfenstrudel and a hot coffee costs $20")
    if funds < 20:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 20:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 20
                print(f"You have ${funds} left. The Topfenstrudel is the best tasting pastry you've ever had and the coffee is taste of paradise!")
                valid = True
            elif buy1 == "n":
                print("You should probably go take a nap at the hotel anyways")
                valid = True
            else:
                print("Invalid input!")
    time.sleep(0.5)
    print("After resting, then spending an insane amount of energy you had no clue you had, for the next few days in the city- you decide to go to a formal ball")
    print("There's no entrance fee and there is no mandatory dress code- but there are stunning formal ball outfits available to rent for $50 for the night")
    if funds < 50:
        print("Unfortunately you don't have enough. You'll have to wear whatever you packed in your suitcase")
    elif funds > 30:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 30
                print(f"You have ${funds} left. You look absolutely gorgeous and you definetely turned heads!")
                valid = True
            elif buy1 == "n":
                print("There's no mandatory dresscode so whatever the nicest thing you have in your suitcase will just make do")
                valid = True
            else:
                print("Invalid input!")
    leftOver = funds
    return leftOver

def Oslo(cost, funds):
    print(space)
    print(f"Great choice! It looks like the flights are only ${cost} too! That leaves you ${funds}")
    print("The first thing you notice upon wandering the city is just how beautiful and how green everything seems. You find yourself at a park pretty fast")
    print("After taking in the scenerary and resting on a bench, you see a small vendor nearby selling Norweigan snacks. They cost $10")
    if funds < 10:
        print("Unfortunately you don't have enough. You'll plan better next vacation")
    elif funds > 10:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to purchase some? y/n ").lower()
            if buy1 == "y":
                funds = funds - 10
                print(f"You have ${funds} left. You don't hesitate to stock up on a mouth watering chocolate bar called Kvikk Lunsj")
                valid = True
            elif buy1 == "n":
                print("You should probably go find some real dinner anyways")
                valid = True
            else:
                print("Invalid input!")
    time.sleep(0.5)
    print("After taking many walks and enjoying the fresh air and incoprated nature in the city, you decide to make 1 last site seeing stop")
    print("The Oslo Opera House has a show playing soon that costs $45, or you could go to the medieval Akershus Fortress for free")
    if funds < 45:
        print(f"Unfortunately you only have ${funds}, which is not enough for the Opera House. You'll have to go to the medieval Akershus Fortress")
    elif funds > 45:
        valid = False
        while valid == False:
            buy1=input(f"You have ${funds}. Would you like to go to the Opera House? y/n ").lower()
            if buy1 == "y":
                funds = funds - 45
                print(f"You have ${funds} left. You enjoy a fun show at the Opera House from the famous marble roof and agree the ticket was definetely worth it")
                valid = True
            elif buy1 == "n":
                print("The Akershus Fortress sounds super cool! You can't beleive how intact the 14th century fortress is and all the history held within it")
                valid = True
            else:
                print("Invalid input!")
    leftOver = funds
    return leftOver



bonus=random.randint(50,150) #Randomly generating numbers for story telling purposes
lottery=random.randint(1775,2050)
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
        travelDisplay() #Goes to the dictionary run through section and starts the chain of Def's that follow
        print("...")
        time.sleep(1)
        print("You definetely feel a little sad when your plane touches down in the US. Going to work might suck but at least you feel refreshed and you promise to take the reminder to breathe with you") #End of the program for the user
        validScratch = True
    else: #Easier to check for inputted invalid string input by keeping the input as a string and labelling 1 and 2 as strings
        print("Invalid input!")




