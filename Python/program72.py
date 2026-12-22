

# just move that loop into seperate class so everyone can use that function
# in this program what we have 
# we have use one variable name as iDigit to store current last digit of the nuber
# and print that number after every loop. so let's run the code
# it is like revers printing of the number
# in next program we now try to pass the number from the user so we can perform same operation on different different numbers


class Digit:

    def DisplayDigit(self):

        iNo = 83294    # just random number
        iDigit = 0      # just one variable iDigit initialize with 0 to keep last digit from the number

        while(iNo != 0):
            iDigit = iNo % 10
            iNo = int(iNo / 10)
            print(f"Last Digit of curruent number: {iDigit}")


class Program72:

    def main(self):

        digit = Digit()
        digit.DisplayDigit()

    

if __name__ == "__main__":
    program = Program72()
    program.main()