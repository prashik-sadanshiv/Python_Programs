
# or if you want you can directly pass the number to the function just like below program



# first write the main function in class

class Digit:

    # this is parameterize function which take argument from the object reference we have to pass two argument, 
    # one is for reference and another is for actual number that we want to pass.
    def DisplayDigit(self, iNo):

        # first take one variable to store current last digit from the number
        iDigit = 0
        
        # now use that number to write business logic
        while(iNo != 0):
            iDigit = iNo % 10       # we use mode % operator to store last digit of the number into iDigit variable
            iNo = int(iNo / 10)          # and / division operator is use to remove last digit of the number

            # Now print the last digit
            print(iDigit)


class Program73:

    def main(self):

        # take one varible to take number from user at runtime
        # iValue = int(input("Enter Number: "))

        #Now we need to create the another class to create function which contain business logic and create object of that clas
        digit = Digit()
        digit.DisplayDigit(3456644)
        

if __name__ == "__main__":
    program = Program73()
    program.main()
