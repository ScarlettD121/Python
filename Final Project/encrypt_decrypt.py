#for the encrytion and decrytion of the names
from cryptography.fernet import Fernet


def encrypt(names, pass_key = None):
    encrypted_names_list = []
    if pass_key == None:
        key = Fernet.generate_key()
        key1 = Fernet(key)
    else:
        key1 = Fernet(pass_key)
        key = pass_key
    for name in names:
        if pass_key == None:
            encoded_name = name.encode()
        else:
            encoded_name = name
        encrypted_names_list.append(key1.encrypt(encoded_name))
    return encrypted_names_list, key



def decrypt(key,names):
    name_list = []
    key = Fernet(key)
    for name in names:
        name_list.append(key.decrypt(name))
    return name_list #name_list is the decrypted list of names
    
