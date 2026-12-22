

# let's move on....

# in this program we try to check one more condition that is updator

# now crete the Digit class

class Digit:

    def DisplayDigit(self, iNo):

        # Check number wheather it is negative, if it negative then update it with positive number
        if(iNo < 0):
            iNo = -iNo

        while(iNo != 0):
            iDigit = iNo % 10   
            iNo = int(iNo / 10)
            print(iDigit)
        

class Program75:


    def main(self):

        iValue = int(input("Enter Number: "))

        digit = Digit()
        digit.DisplayDigit(iValue)


if __name__ == "__main__":
    program = Program75()
    program.main()

# let's run the code,
# it's working fine now check with negative number what we get