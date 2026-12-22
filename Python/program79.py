

# in last program we have return the summetion of the digit's, in this program we try to improve the code


class Digit:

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


class Program79:

    def main(self):

        iValue = int(input("Enter Number: "))

        digit = Digit()

        iResult = digit.SumOfDigit(iValue)

        print("Summetion of digit is: ", iResult)


if __name__ == "__main__":
    program = Program79()
    program.main()