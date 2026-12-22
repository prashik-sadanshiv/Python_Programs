
# let's optimize the last code

class ArithmaticLogic:

    # we are not creating static method so will need to provide self as referece 
    def CheckDivisibilty(self, no):

        if((no % 5) == 0):
            if((no % 3) == 0):
                print(f"{no} is divisible by both number: ")
            else:
                print(f"{no} is divisible by 5 only")

        elif((no % 3) == 0):
            print(f"{no} is divisible by 3 only")

        else:
            print(f"{no} is not divisibly by any number:")


class Program54:

    def main(self):

        No = int(input("Enter Number: "))

        # creating the object of ArithmaticLogic class
        arithmaticLogic = ArithmaticLogic()
        arithmaticLogic.CheckDivisibilty(No)


if __name__ == "__main__":
    program = Program54()
    program.main()


