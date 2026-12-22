


# let's try to optimize the same code using the concept of time complexity

# what's the difference... we are reducing the number of iteration of loops means saving some time..

# let's just try to prove by counting the number of iteration...
class Arithmatic:

    def SumFactorial(self, no): # if no = 20

        iSum = 0
        iterCounter = 0
        for iCnt in range(1, int((no/2) + 1)):
            iterCounter += 1            
            if((no % iCnt) == 0):
                iSum = iSum + iCnt

        print(f"Number of teration {iterCounter}")  # Number of iteration will be 10 after using n/2
        return iSum
    
class Program59:

    def main(self):

        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        
        Result = arithmatic.SumFactorial(No)

        print("Summetion of the Factorial is :", Result)


if __name__ == "__main__":
    program = Program59()
    program.main()


