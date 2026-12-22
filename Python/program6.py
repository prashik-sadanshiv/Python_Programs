


def Addition(iNo1, iNo2):

    iAns = 0
    iAns = iNo1 + iNo2
    return iAns


def main():

    iValue1 = int(input("Enter number: "))
    iValue2 = int(input("Enter number: "))

    iResult = Addition(iValue1, iValue2)

    print("Addition is: ", iResult)


main()
