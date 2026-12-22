

# let's do one more step to good programming practice that is we should not write bussiness logic into the main class
# so we will that bussines logic into different class so everyone can use that function 


class Digits:

    def DisplayDigits(self):

         # for now we just take hardcoded value 
        iNo = 7845      # just random number

        print(f"Number is {iNo}")       # 7845

        # just print the last digit of that number using mode operator %
        print(iNo % 10)             # 5

        #Now remove that last digit from the number 
        iNo = int(iNo / 10)             # 784

        print(f"Number is {iNo}")   # 784

        # Now this three step we will continue until remove all digit's from the number
        print(iNo % 10)             # 4
        
        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 78

        print(f"Number is {iNo}")   # 78

        print(iNo % 10)             # 8
        
        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 7

        print(f"Number is {iNo}")   # 7


        print(iNo % 10)             # 7

        #Now remove that last digit from the number 
        iNo = int(iNo / 10)              # 0

        print(f"Number is {iNo}")   # 0


# now create the main class to call that function from Digits class

class Program70:

    def main(self):

        # create the object of Digits class
        digit = Digits()
        digit.DisplayDigits()


if __name__ == "__main__":

    program = Program70()
    program.main()