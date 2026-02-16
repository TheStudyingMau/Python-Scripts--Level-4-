# Old Concept Design of Pokemart Vending Machine
#################################################

def wall(dictionary,variable):
    wall = True
    while wall == True:
        while not variable.isdigit():
                print("The input is invalid please try again.")
                variable=input("# Which one will you buy?: ")
                
        for key, value in dictionary.items():
            if key == variable:
                try:
                    while "Out of Stock" in value[0] and variable == key:
                        print("The requested item is not available. Please try again.")
                        variable=input("# Which one will you buy?: ")
                except:
                    wall = False



def display(dicitionary):
    print("##############################\n")
    print("# Welcome to the Pokemart Vending Machine!")
    print(f"# Your Currency: ${currency}\n")
    print("# Items Available:")

    for key,value in dicitionary.items():
        print(f"[{key}]: {value[2]} ({value[0]}) - ${value[1]}")

    print("- Back: ") 
    print("##############################\n")
    return 
          
def Newstock(dictionary):
    checkitems = 0
    count = 0
    for value in dictionary.values():
        count = count + 1
        if value[0] == "Out of Stock":
            checkitems = checkitems + 1 

    if checkitems == count:
        return True
    else:
        pass


currency = 10000

# Pokestock
Potion = [10, 300, 'Potion']
PokeBall = [25, 200, 'Pokeball']
GreatBall = [30, 600, 'Greatball']
# Masterstock
MaxPotion = [35,500,'Max Potion']
MasterBall = [25, 100000, 'Masterball']
# Finalstock
Goldmedal = [1,0,'Gold Medal']

pokestock = {"1":Potion, "2":PokeBall, "3":GreatBall}
masterstock = {"1":MaxPotion, "2":MasterBall}
finalstock = {"1":Goldmedal}

#############################
# System

Newstock(pokestock)
if (Newstock(pokestock)) is True:
    pokestock = masterstock

while True:
    
    display(pokestock)
    choice=input("# Would you like to buy or exit?: ")

    if choice.lower() == "metaversepass":
        currency = currency + 1000
        continue

    if choice.lower() == "theanonymousmaugift":
        currency = currency + 9999999999999999
        continue

    if choice.lower() == "exit":
        print("Closing program...")
        break
    
    while choice.lower() != "exit" and choice.lower() != "buy":
        choice=input("# Would you like to buy or exit?: ")

    if choice.lower() == "buy":
        pass

    choice= input("# Which one will you buy?: ")

    wall(pokestock,choice)
    while choice.isdigit() and choice not in pokestock.keys():
        print("Your request item is outside what's available. Please try again.")
        choice=input("# Which one will you buy?: ")
    
    
    for key, value in pokestock.items():
        if key == choice:
                amount = (input(f"How many {value[2]}s would you want?: "))

                while not amount.isdigit():
                        (print("Input invalid. Try agian."))
                        amount = (input(f"How many {value[2]}s would you want?: "))

                if amount.isdigit():
                    amount=int(amount)

                while amount > value[0]:
                    print("The amount you are requesting exceeded the available stock. Please try again.")
                    amount = (input(f"How many {value[2]}s would you want?: "))

                    while not amount.isdigit():
                        (print("Input invalid. Try agian."))
                        amount = (input(f"How many {value[2]}s would you want?: "))

                    if amount.isdigit():
                        amount=int(amount)

                confirmation = (input(f"It will be {amount*value[1]} Pokedollars.\nWould you like to confirm your order?\n-Yes -No\n: " ))

                if confirmation.lower() == "no":
                    continue

                while confirmation.lower() != "yes" and confirmation.lower() !=  "no":
                    confirmation = (input(f"It will be {amount*value[1]} Pokedollars.\nWould you like to confirm your order?\n-Yes -No\n: " ))

                if (amount*value[1]) > currency:
                    print("You don't have enough Pokedollars to go through the transaction.")
                    continue

                if confirmation.lower() == "yes":
                    if amount > 1:
                        
                        payment = input("Enter the amount of pokedollars to pay: ")
                        while not payment.isdigit():
                            payment = input("Enter the amount of pokedollars to pay: ")
                        if payment.isdigit():
                            payment = float(payment)

                            while payment < (amount*value[1]):
                                print("The amount is not enough to pay the funds. Please try again.")
                                payment = input("Enter the amount of pokedollars to pay: ")

                                while not payment.isdigit():
                                    payment = input("Enter the amount of pokedollars to pay: ")
                                payment = float(payment)

                        change = payment - (amount*value[1])

                        print(f"Buying {amount} {value[2]}s...\n")
                        print(f"Returning {change} pokedollars...")
                        value[0] = value[0] - (amount) 
                        currency = currency - (payment)

                    else:
                        payment = input("Enter the amount of pokedollars to pay: ")
                        while not payment.isdigit():
                            payment = input("Enter the amount of pokedollars to pay: ")
                        if payment.isdigit():
                            payment = float(payment)
                            
                            while payment < (amount*value[1]):
                                print("The amount is not enough to pay the funds. Please try again.")
                                payment = input("Enter the amount of pokedollars to pay: ")

                                while not payment.isdigit():
                                    payment = input("Enter the amount of pokedollars to pay: ")
                                    payment = float(payment)
                                    
                        change = payment - (amount*value[1])

                        print(f"Buying {amount} {value[2]}...\n")
                        print(f"Returning {change} pokedollar...")
                        value[0] = value[0] - 1
                        currency = currency - (payment)

                    if value[0] == 0:
                        value[0] = "Out of Stock"
                        value[1] = ""
                    
                    continue
    
    


