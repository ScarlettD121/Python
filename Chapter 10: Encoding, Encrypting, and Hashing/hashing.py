#Scarlett Dowdle
#November 30, 2026
#DESCRIPTION: hash user input using sha256
import hashlib

def main():
    data = input("Enter the message to hash: ")
    data_hash = sha256hash(data)

    print("Hashed: ",data_hash)

def sha256hash(data):
    data_bytes = data.encode()
    data_hashed = hashlib.sha256(data_bytes)
    data_hex = data_hashed.hexdigest()
    return data_hex

main()