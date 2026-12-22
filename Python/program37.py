

class Iteration:

    def Display(self, no):

        if(no <= 0):    # Input Filter
            print("Invalid Input")

        for x in range(no):
            print(f"Hello World.. {x}")


class Program37:

    def main(self):

        n1 = int(input("Enter number: "))

        iteration = Iteration()
        iteration.Display(n1)


if __name__ == "__main__":
    program = Program37()
    program.main()
