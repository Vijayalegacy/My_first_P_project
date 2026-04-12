import random
import math
#taking the lower and upper limit
lower= int(input("ENTER THE LOWER BOUND:"))
upper=int(input("ENTER THE UPPER BOUND:"))

#Let's generate a random number between the bounds
x=random.randint(lower,upper)
print("\nYou have only",round(math.log(upper-lower+1,2)),"chances to guess the random inteager\n\t\t","ALL THE VERY BEST")

#Initializing the number of guess
count=0
while count<math.log(upper-lower+1,2):
    count += 1
    # taking guess number
    guess = int(input("Guess a number:- "))
 
    # Condition testing
    if x == guess:
        print("Congratulations you did it in ",
              count, " try")
        # Once guessed, loop will break
        break
    elif x > guess:
        print("You guessed too small!")
        if (x-guess<=3):
            print("\n\tBut you are very close")
        elif(x-guess>=20):
            print("\n\tAND YOU ARE VERY FAR AWAY")
    elif x < guess:
        print("You Guessed too high!")
        if (guess-x<=3):
            print("\n\tBut you are very close")
        elif(guess-x>=20):
            print("\n\tAND YOU ARE VERY FAR AWAY")
    #If the guessing turn gets over
    if count >= math.log(upper - lower + 1, 2):
        print("\nThe number is %d" % x)
        print("\tBetter Luck Next time!")