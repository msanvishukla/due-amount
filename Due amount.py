print("Shpokeeper:  The total is £8.50")
user = int(input("How much do you pay? "))
rem = user - 8.50 
if user>8.5:
    print("Your change is £",rem)
elif user<8.5:
    i = str(rem)
    if len(i) == 1:
        change = rem * 10
        print("You need to pay",change,"pounds")
    if len(i) == 2:
        change = rem * 100
        print("You need to pay",change,"pounds")    
else:
    print("Error")