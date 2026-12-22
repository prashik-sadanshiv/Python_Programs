import sys

class CheckNumber:

    def Maximum(no1, no2):
        if(no1 > no2):
            print(f"The largest Number is {no1}")
        else:
            print(f"The largest Number is {no2}")


class Program27:

    def main(self):

        n1 = int(input("Enter Number: "))
        n2 = int(input("Enter Number: "))

        CheckNumber.Maximum(n1, n2)

if __name__ == "__main__":
    obj = Program27()
    sys.exit(obj.main())