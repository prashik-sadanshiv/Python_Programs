

# In last code we have seen that for counting we don't require do display last digit so we can remove that code



# last program was good but not better way to write print function it same function or helper function..
# what if we want the value return to perform another operation so in this program we try to return the count of digit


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


class Program76:


    def main(self):

        iValue = int(input("Enter Number: ")) # input from user

        #let's create the object for digit class

        digit = Digit()   # reference name should be same as class name.. it is not compulsary but it a convention good practice
        iCount = digit.DigitCount(iValue)   # DigitCount is the function which will return the count of the numbers

        print(f"Total number of digit in number is: {iCount}")


if __name__ == "__main__":
    program = Program76()
    program.main()

    

