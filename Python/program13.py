import sys

def Addition(iNo1, iNo2):

    iAns = iNo1 + iNo2
    return iAns


def main():

    try:
        iValue1 = int(input("Enter number: "))
        iValue2 = int(input("Enter number: "))
    except ValueError:
        print("Invalid Input: ", file=sys.stderr) 
        return 1

    iResult = Addition(iValue1, iValue2)    
    print("Addition is: ",iResult)

    print("Valid Input\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())