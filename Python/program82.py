




# now just try to find the average to the digit's what are the things we will required for that
# Sum of the digit's and count of the number of digit's 
# let's do that

# now we will see what we can improve in this program, 
class Digit:

    def AverageDigit(self, iNo):

        iSum = 0        # for summetion we must initailize it with zero
        iCount = 0      # counter must initialize with zero.... 
       # just for understanding in python we don't need to initialize the variable 

        while(iNo != 0):
            # this is nothing but the business logic for those who just started to watch.....
            iSum = iSum + (iNo % 10)
            iNo = int(iNo / 10)
            iCount += 1

        # there is one more improvment we can do that return value with typcasting we want that average number in integer value... otherwise we can keep it as it is
        return int(iSum / iCount)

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

