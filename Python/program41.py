
class Iteration:

    # This is the non static function
    def Display(self, no):

        if(no <= 0):
            print("Invalid Input...")
            return 1

        for x in range(no):
            print(f"Iteration number: {x}")


class Program41:

    def main(self):

        #Accepting the number from user
        iValue = int(input("Enter the Number: "))

        # creating the object of Iteration class
        iteration = Iteration()
        iteration.Display(iValue)
        
if __name__ == "__main__":
    program = Program41()
    program.main()


