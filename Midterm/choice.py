#Scarlett Dowdle
#November 6, 2026
#DESCRIPTION: ask the user to input a choice based on the provided menu
import menu
import circle
import rectangle


def choice():
    menu.menu()
    print()
    user_choice = int(input("What is your choice? "))
    
    if user_choice == 1:
        print()
        result = circle.circle_area()
        print()
        return result

    elif user_choice == 2:
        print()
        result = rectangle.rect_area()
        print()
        return result
    else:
        print()
        print("Invalid selection.")
        print()