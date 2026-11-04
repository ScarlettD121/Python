#Scarlett Dowdle
#October 30, 2026
#DESCRIPTION: use functions from unility module to preform calculations
import calc_util as cal

def main():
    print("Welcome to the Calculator")
    print()

    num1 = float(input("What is the first number? "))
    num2 = float(input("What is the second number? "))
    print()

    print(f"SUM =  {cal.add(num1,num2)}")
    print(f"DIFFERENCE =  {cal.subtract(num1,num2)}")
    print(f"PRODUCT =  {cal.multiply(num1,num2)}")
    print(f"QUOTIENT =  {cal.divide(num1,num2)}")
    
    print()
    print("Have a nice, mathy day.")

main()