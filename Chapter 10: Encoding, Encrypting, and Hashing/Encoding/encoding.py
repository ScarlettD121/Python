#Scarlett Dowdle
#November 30, 2026
#DESCRIPTION: Encode data from a file into base64
import base64


filename = input("File name? ")
with open(filename, 'r') as f:
    data = f.read()
data_byte = data.encode('ascii')
data_base64 = base64.b64encode(data_byte)

print(data_base64)