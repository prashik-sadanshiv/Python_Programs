


class Iteration:


    #creating static funtion/method and calling it using class name
    # do not require to pass two argument so we reomved which take referece as argument
    @staticmethod
    def Display(no):

        if(no <= 0):
            print("Invalid Input...")
            return 1

        for x in range(no):
            print(f"Iteration no: {x}")

# main class
class Program42:

    def main(self):

        # taking input from user 
        iValue = int(input("Enter Number:"))

        #calling static method using class name
        Iteration.Display(iValue)


# calling main function from Program42 class

if __name__ == "__main__":

    program = Program42()
    program.main()