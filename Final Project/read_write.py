#file to read and write the text files with the names of who is able to be picked
from encrypt_decrypt import *

def read_file(filename):
    name_list = []
    with open(filename, 'r') as f:
        name_list_encrypted = f.read().splitlines() #read the file and names and adds them to a list without line break character
    with open(filename + "-key", 'r') as keyfile:
        key = keyfile.read()
    key = key.encode()
    names = decrypt(key,name_list_encrypted)
    for name in names:
        name_list.append(name)
    return name_list, key

def write_file(filename,names,key):
    with open(filename, 'w') as f:
        for name in names:
            name = name.decode()
            f.write(name + "\n")

    with open (filename + "-key", 'w') as f:
        key = key.decode()
        f.write(key)
    