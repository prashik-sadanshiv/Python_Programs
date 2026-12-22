

# Display the factorials of the give number:


class Arithmatic:

    def DisplayFactorial(self, no):

        print(f"Factorial of the {no} are:")
        for iCnt in range(1, no):
            if((no % iCnt) == 0):
                print(iCnt)


class Program57:

    def main(self):

        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        arithmatic.DisplayFactorial(No)


if __name__ == "__main__":
    program = Program57()
    program.main()
