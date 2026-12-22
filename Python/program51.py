
# Input: 5
# Output: 120 (factorial)

class Arithmatic:

    def Factorial(self, no):

        if(no <= 0):
            print("Invalid Input")

        iSum = 1   # 0 multiply by any number will become zero so number should start from 1
        for iCnt in range(1, no+1):
            iSum = iSum * iCnt

        return iSum


class Program51:

    def main(self):

        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        Result = arithmatic.Factorial(No)

        print(f"Factorial of {No} is: {Result}")


if __name__ == "__main__":
    program = Program51()
    program.main()


