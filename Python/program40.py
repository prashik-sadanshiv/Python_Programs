
import sys

class Iteration:

    # // Non static function so need to create object for this class call non static function
    def Display(no):

        if(no <= 0):
            print("Invalid Input..")
            return

        for x in range(no):
            print(f"loop Number : {x}")



class Program40:

    def main(self):

        ivalue = int(input("Enter number: "))

        Iteration.Display(ivalue)


if __name__ == "__main__":
    program = Program40()
    sys.exit(program.main())