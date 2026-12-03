#Scarlett Dowdle
#November 30, 2026
#DESCRIPTION: Decode data from a file in base64 to ascii
import base64

filename = input("File name? ")
with open(filename, 'r') as f:
    base64_data = f.read()
data_byte = base64.b64decode(base64_data)
print(data_byte)