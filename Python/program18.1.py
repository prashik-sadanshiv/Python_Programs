import sys

def CheckEven(ino):

    if((ino % 2) == 0):
        print("Is is Even Number: \n")
    else:
        print("Is is not Even Number: \n")


def main():

    value = int(input("Enter number: "))

    CheckEven(value)


if __name__ == "__main__":
    sys.exit(main())