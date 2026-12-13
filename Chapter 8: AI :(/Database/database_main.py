#Scarlett Dowdle
#November 14, 2026
#Description: reads or write files from user input using a dictionary

import gather_data
import read_write

again = "y"

def main():
    print("Welcome to the database.")
    print()
    while again == "y":
        choose_option()


def choose_option():
    print("Choose an option")
    print("1: Input data")
    print("2: Read data")
    print()
    choice = int(input("Selection: "))
    if choice == 1:
        gather_data.get_data()
        again = input("Would you like to go agian? (y/N): ")
        again = again.lower()
        if again != "y":
            quit()
    if choice == 2:
        filename = input("What is your name? ")
        print()
        person_data = read_write.read_dict_from_file(filename)
        if person_data == 404:
            exit()
        print()
        print(f'Name: {person_data["name"]}')
        print(f'Age: {person_data["age"]}')
        print(f'City: {person_data["city"]}')
        print(f'Data is from the year: {person_data["current_year"]}')
        print()
        again = input("Would you like to go agian? (y/N): ")
        again = again.lower()
        if again != "y":
            quit()
    else:
        print("Invalid option! Try again.")
        print()
        
main()