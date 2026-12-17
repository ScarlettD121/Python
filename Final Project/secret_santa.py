#Scarlett Dowdle

#Generate a name for a secret santa thing from names the use inputs and store the names in an encrypted file
from encrypt_decrypt import *
import read_write
import random



def main():
    print("--WELCOME TO SECRET SANTA--")
    print()
    print("0: Input names")
    print("1: Draw your name")
    choice = int(input("Input 0 or 1: "))

    if choice == 0:
        gather_info()
    elif choice == 1:
        generate_name()
    else: #any invalid option
        print("Are you ok?")
        print()
        print()
        main()

def gather_info():
    i = 0
    names = []
    print()
    group_name = input("What is the name of the group? ")
    num_people = int(input("How many people are in this group? "))

    while i<=num_people-1:
        name = input(f"What is name {i+1}? ") # ask for each name in the group
        name = name.upper() #All caps to make capitalization not an issue
        names.append(name)
        i+=1
    names_list, key = encrypt(names)
    read_write.write_file(group_name,names_list,key)

def generate_name():
    print()
    users_name = input("What is your name? ")
    group_name = input("What is the name of the group? ")
    users_name = users_name.upper()

    name_list, key = read_write.read_file(group_name)
    users_name = users_name.encode()
    if users_name in name_list:
        name_list.remove(users_name)
    name = random.choice(name_list)
    if users_name in name_list:
        name_list.append(users_name)
    print()
    print()
    print(f"The person you have is.....{name.decode()}")
    name_list.remove(name)

    name_list_encrypted, key = encrypt(name_list,key)
    read_write.write_file(group_name,name_list_encrypted,key)



main()





#reflection
'''
How did you choose the goal of your program?
    I chose the goal of an encrypted file based secret santa generator with me and and some friends were thinking of how we might to a secret santa without being in the same 
    location and jokingly suggested writing a python script for it.

What part of this project challenged you the most? How did you work through that challenge?
    Likely encoding and data types, I kept having error where it was the wrong data type and could not be encoded. I looked for where the encoding was supposed to happed and printed 
    the values and/or type, until I fixed it, and the next one came.

If you had 10 more hours to improve or expand your program, what would you change? Why?
    I'd add more detailed fetures like a way to exclude anyone you don't know in case you don't really know someone in the group, and add some way to not have the encryption key in 
    plain text because if someone really wanted to know who had been picked already the encryption won't really stop them if the key is just there.
'''