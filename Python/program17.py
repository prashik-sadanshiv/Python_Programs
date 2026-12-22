
import sys


def main():

    value = 0
    try:
        value = int(input("Enter Number: "))
        assert value.is_integer(), "Value is not integer"
        
    except ValueError:
        raise ValueError("Enter Integer number only")

    if((value % 2) == 0):
        print("It is Even Number: \n")
    else:
        print("It is Odd Number: \n")


if __name__ == "__main__":
    # sys.exit(main())
    raise SystemExit(main())


