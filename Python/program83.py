

# Now let's try to add all this function together and call all of them from main function to perform the operation









# now just try to find the average to the digit's what are the things we will required for that
# Sum of the digit's and count of the number of digit's 
# let's do that

# now we will see what we can improve in this program, 
class Digit:

    def DigitCount(self, iNo):

        # take one counter Variable to count the total digit's currely initialize with zero
        iCount = 0
        # check negative number
        if(iNo < 0):
            iNo = -iNo

        while(iNo != 0):
            iNo = int(iNo / 10)
            iCount += 1

        # this return function will return total number of digit's into number
        return iCount


    def SumOfDigit(self, iNo):

        iSum = 0

        if(iNo < 0):
            iNo = -iNo

        while(iNo != 0):
            # what we have done here 
            # we have removed iDigit variable which was use to store current last digit from the number and that operation added into below logic
            iSum = iSum + (iNo % 10)
            iNo = int(iNo / 10)

        return iSum


    def AverageDigit(self, iCount, iSum):

        Avg = iSum / iCount
        return Avg
    
class Program80:

    def main(self):

        iValue = int(input("Enter Number: "))

        digit = Digit()
        
        iCount = digit.DigitCount(iValue)

        iSummetion = digit.SumOfDigit(iValue)
        
        avgResult = digit.AverageDigit(iCount, iSummetion)

        print("Average of the digit's is: ", avgResult)


if __name__ == "__main__":
    program = Program80()
    program.main()

# let's run the program then we check scope of improvement 

