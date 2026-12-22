

class Iteration:

    def Display(self, no):

        for x in range(no):
            print("Hello World...")


class Program36:

    def main(self):

        No = int(input("Enter Number: "))

        iteration = Iteration()
        iteration.Display(No)


if __name__ == "__main__":
    program = Program36()
    program.main()
