


# now just try to find the average to the digit's what are the things we will required for that
# Sum of the digit's and count of the number of digit's 
# let's do that

# now we will see what we can improve in this program, let's keep this file as it is and use another file to improve

class Digit:

    def AverageDigit(self, iNo):

        iDigit = 0
        iSum = 0
        iCount = 0
       # just for understanding in python we don't need to initialize the variable 

        while(iNo != 0):
            iDigit = iNo % 10
            iSum = iSum + iDigit
            print(iSum)

            iNo = int(iNo / 10)
            iCount += 1

        print(iCount)
        print(iSum)

        Avg = iSum / iCount
        return Avg

class Program80:

    def main(self):

        iValue = int(input("Enter Number: "))

        digit = Digit()

        avgResult = digit.AverageDigit(iValue)

        print("Average of the digit's is: ", avgResult)


if __name__ == "__main__":
    program = Program80()
    program.main()

# let's run the program then we check scope of improvement 

