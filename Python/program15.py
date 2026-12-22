
from program14 import Addition, Substraction, Multiplication


def main():

    iValue1 = int(input("Enter Number: "))
    iValue2 = int(input("Enter Number: "))

    iResult = Addition(iValue1, iValue2)
    print("Addition is: ", iResult)

    iResult = Substraction(iValue1, iValue2)
    print("Substraction is: ", iResult)

    iResult = Multiplication(iValue1, iValue2)
    print("Multiplication is ", iResult)

main()
