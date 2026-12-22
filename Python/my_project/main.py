import sys
from operations.calculator import *

def main():

    try:
        iVal1 = int(input("Enter number: "))
        iVal2 = int(input("Enter number: "))

    except ValueError as e:
        print("Invalid input: ", e)
        return 1
    
    iRes = Addition(iVal1, iVal2) 
    print("Addition is: ", iRes)

    iRes = Substraction(iVal1, iVal2)
    print("Substraction is: ", iRes)

    iRes = Multiplication(iVal1, iVal2)
    print("Multiplication is: ", iRes)

    iRes = Division(iVal1, iVal2)
    print("Division is: ", iRes)

    return 0

if __name__ == "__main__":
    sys.exit(main())