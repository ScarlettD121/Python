#Scarlett Dowdle
#November 6, 2026
#DESCRIPTION: Calculate the area of a circle

def circle_area():
    radius = float(input("What is the radius of the circle? "))
    pi = 3.14
    area = pi * pow(radius,2)
    print("The area of the circle is",area)
    return f"The area of the circle is {area}"