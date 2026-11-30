#Scarlett Dowdle
#November 18, 2026
#DESCRIPTION: output the contents of the file requested by the user

filename = input("File name? ")
print()
file = open(filename, 'r')
contents = file.read()
print(contents)
file.close()