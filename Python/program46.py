

# Input = 5
# output:- *   *   *   *   *


class DisplayPattern:

    def Display(self, no):

        if(no <= 0):
            print("Invalid Input...")
            return 1

        # using while loop
        counter = 1
        while(counter <= no):
            print("*    ",end="")

            counter += 1

        print()

class Program46:

    def main(self):

        iValue = int(input("Enter Number: "))

        displayPattern = DisplayPattern()

        displayPattern.Display(iValue)

if __name__ == "__main__":
    program = Program46()
    program.main()
