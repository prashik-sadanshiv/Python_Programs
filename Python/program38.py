

class Iteration:

    def Display(no):

        for x in range(no):
            print(f"Hello World..{x}")


class Program38:

    def main(self):

        iValue = int(input("Enter Number: "))

        Iteration.Display(iValue)


if __name__ == "__main__":
    program = Program38()
    program.main()