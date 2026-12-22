
import sys


def main():

    value = int(input("Enter Number: "))

    if((value % 2) == 0):
        print("It is Even Number: \n")
    else:
        print("It is Odd Number: \n")


if __name__ == "__main__":
    sys.exit(main())

    # raise SystemExit(main())


