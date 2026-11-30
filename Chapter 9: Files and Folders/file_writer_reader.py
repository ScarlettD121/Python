#Scarlett Dowdle
#November 18, 2026
#DESCRIPTION: add a string requested by the user to a file and output the contents of the file

filename = input("File name? ")
string_to_add = input("Word to add? ")
print()

with open(filename, 'a') as file:
    file.write(string_to_add + "\n")
with open(filename, 'r') as file:
    contents = file.read()
    print(contents)