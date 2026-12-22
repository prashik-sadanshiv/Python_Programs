

# if we can take out the last digit after each iteration so can also add that number and perform addition of that number

class Digit:

    def SumOfDigits(self, iNo):

        # let's take some variable to perform summetion of digit's
        iDigit = 0  # to take last digit of current number
        iSum = 0    # to store addition of last digit

        if(iNo < 0):        # updator...
            iNo = -iNo


        while(iNo != 0):
            iDigit = iNo % 10   
            iSum = iSum + iDigit
            iNo = int(iNo / 10)


        # Now return the summetion of the digit's 
        return iSum

class Program78:

    def main(self):

        iValue = int(input("Enter Number: "))   # take input from user

        digit = Digit()

        iSummation = digit.SumOfDigits(iValue)    # iSummation variable is use to store return value of sum of digit's 

        print(f"Sum of the digit's is: {iSummation}")


# call the main funciton
if __name__ == "__main__":
    program = Program78()
    program.main()