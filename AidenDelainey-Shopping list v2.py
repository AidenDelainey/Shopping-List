##---------------------##
#) Shopping List v2    (#
#) Aiden Delainey      (#
#) 2 june 2025         (#
##---------------------##


### imports ###

import time

#### lists ####

shopping_list = {}

## Functions ##

def relist(dct):
    print("Heres what you got")
    for item, amount in dct.items():  # dct.iteritems() in Python 2
        print(f"{item} - ${amount}")
    costs = sum(dct.values())
    print(f"Total - ${costs}")

## Main Code ##

print('-' * 35)
print("Welcome to Shopping List Maker v2")
print('-' * 35)

while 1:
    print("")
    print('-' * 10)
    user = input("What would you like to do: 1 - ADD, 2 - REMOVE, 3-PRINT LIST, 4-EXIT > ")
    
    if user == "1":
        print('-' * 10)
        adding = input("What would you like to add: ")
        try:
            costing = int(input("And how much does it cost(do not add the symbol): "))
            costing += 0
        except:
            print("That wasn't a number or there was a symbol")
        else:
            shopping_list[adding] = costing
            print("You have", len(shopping_list), "items in your list")
    
    elif user == "2":
        print('-' * 10)
        removing = input("What would you like to remove: ")
        if removing in shopping_list:
            del shopping_list[removing]
            print("Item removed")
        else:
            print("That's not in your list")
    print("You have", len(shopping_list), "items in your list")
    elif user == "3":
        print("")
        relist(shopping_list)
        print("You have", len(shopping_list), "items in your list")
        time.sleep(2)

    elif user == "4":
        print("Here is your list to end things off")
        relist(shopping_list)
        print("You have", len(shopping_list), "items in your list")
        time.sleep(2)
        break
    else:
        print("That wasn't an option")
        print("Pick a number that corrisponds to the thing you wan't to do")
        
print('-' * 35)
print("Thanks for using Shoping List Maker v2")
print("Hope you have a Great Day")
print('-' * 35)