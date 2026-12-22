import sys

def CheckEven(ino):

    if ino % 2 == 0:
        return True
    else:
        return False


def main():

    try:
        value = int(input("Enter Number:"))

    except ValueError:
        print("Invalid Input")
        return 1

    Ans = CheckEven(value)
    if Ans == True:
        print("It is Even Number: ")
    else:
        print("It is Odd Number: ")

    
if __name__ == "__main__":
    sys.exit(main())

    