import random, math
from decimal import Decimal
computerNumber = math.floor(random.uniform(0, 100)) 


def Check():
    userNumber = (int(input("Enter a number: "))) 
    if (userNumber > computerNumber):
        print("Lower")
        Check()
    elif (userNumber < computerNumber):
        print("Higher")
        Check()
    elif (userNumber == computerNumber):
        print("Correct!")

Check()