#Scarlett Dowdle
#November 6, 2026
#DESCRIPTION: ask if the user would like the use the tool again and loop the choice function
import choice

results = []
def loop():
    again = "y"
    while again == "y":
        results.append(choice.choice())
        again = input("Would you like to play again (y/n)? ")