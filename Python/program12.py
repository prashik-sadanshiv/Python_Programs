import sys

def main():
    print("Enter number: ")

    try:
        no = int(input())

    except ValueError:
        print("Invalid Input", file=sys.stderr)
        return 1

    print("Input is Valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
    