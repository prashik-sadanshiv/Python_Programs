

def Addition(
            iNo1, 
            iNo2
            ):

    iResult = iNo1 + iNo2
    return iResult


def main():

    iValue1 = int(input("Enter value: "))
    iValue2 = int(input("Enter value: "))

    iResult = Addition(iValue1, iValue2)

    print("Addition is: ", iResult)


main()