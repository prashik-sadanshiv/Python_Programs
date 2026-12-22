

# it is not good practice to pring the output in helping function of where we write our business logic so we should return the result

class Iteration:

    #non static function so need to create the object
    def CountAddtion(self, no):     # no will be 5

        if(no <= 0):    # will check the condition no should be greater that 0
            print("Invalid input..")
            return 1

    # for loop condition to count the number in the range of 1 to given number ex. 5
        iCount = 0
        for x in range(1, no+1):
            iCount = iCount + x

    # return the total iCount value to the main function from where this function is get called
        return iCount


class Program44:

    def main(self):

        iValue = int(input("Enter Number: "))   # input is 5

        # create the object of Iteration class
        iteration = Iteration()

        # pass the iValue to the CountAddition funtion using reference and use iResult variable to collect the return value from that function
        iResult = iteration.CountAddtion(iValue)
        print("Total count of the Number is ", iResult)


if __name__ == "__main__":
    program = Program44()
    program.main()