#Scarlett Dowdle
#November 6, 2026
#DESCRIPTION: Calculate the area of a rectangle

def rect_area():
    length = float(input("What is the length of the rectangle? "))
    width = float(input("What is the width of the rectangle? "))
    area = length * width
    print("The area of the rectangle is", area)
    return f"The area of the rectangle is {area}"