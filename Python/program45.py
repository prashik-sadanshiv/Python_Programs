

# will use the while loop

class Iteration:

    def Display(self, no):

        iCounter = 1
        while(iCounter <= no):
            print(f"loop Number: {iCounter}")

            #Most important is to don't forget to increment the counter number
            iCounter += 1


class Program45:

    def main(self):

        iValue = int(input("Enter Number: "))

        # Non static function so will create the object
        iteration = Iteration()
        iteration.Display(iValue)

if __name__ == "__main__":
    program = Program45()
    program.main()

    