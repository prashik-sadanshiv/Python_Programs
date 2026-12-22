

# printing Iteration number before sentence

class Iteration:

    #non static method so need to pass two argument one is object referance and another one is value
    def Display(self, no):

        if(no <= 0):
            print("Invalid input....")
            return 1

        for x in range(no):
            print(f"{x} is Loop number...")



class Program43:

    def main(self):

        iValue = int(input("Enter Number: "))

        iteration = Iteration()
        iteration.Display(iValue)


if __name__ == "__main__":
    program = Program43()
    program.main()