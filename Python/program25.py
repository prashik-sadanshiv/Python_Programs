import sys

class Arithmatic:

    def Addition(no1, no2):
        return no1 + no2

    def Substraction(no1, no2):
        return no1 - no2

    def Multiplication(no1, no2):
        return no1 * no2

    def Division(no1, no2):
        return no1 / no2


# class Program25:

def main():

    value1 = int(input("Enter Number: "))
    value2 = int(input("Enter Number: "))

    ans = Arithmatic.Addition(value1, value2)
    print("Addition is: ", ans)

    ans = Arithmatic.Substraction(value1, value2)
    print("Substraction is: ", ans)

    ans = Arithmatic.Multiplication(value1, value2)
    print("Multiplication is: ", ans)

    ans = Arithmatic.Division(value1, value2)
    print("Division is: ", ans)

if __name__ == "__main__":
    sys.exit(main())

