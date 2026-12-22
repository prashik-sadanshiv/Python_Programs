

# return the factorial of the number: 

class Arithmatic:

    def Factorial(self, no):

        if(no <= 2):
            print("Invalid Input")
            return 1

        iFact = 1
        for iCnt in range(1, no+1):
            iFact = iFact * iCnt

        return iFact
    
class Program55:

    def main(self):
        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        Result = arithmatic.Factorial(No)

        print(f"Factorial is: ", Result)


if __name__ == "__main__":
    program = Program55()
    program.main()

    


        