

# Now just optimize the DisplayFactorial function code


class Arithmatic:

    def DisplayFactorial(self, no):

        # for iCnt in range(1, int((no/2) + 1)): this business logic will half the number of iteration by dividing the no by 2
        # so it is the better that previouse code
        print(f"Factorial of {no} are: ")
        for iCnt in range(1, int((no/2)+1)):
            if(no % iCnt) == 0:
                print(iCnt)


class Program58:

    def main(self):

        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        arithmatic.DisplayFactorial(No)


if __name__ == "__main__":
    program = Program58()
    program.main()

    