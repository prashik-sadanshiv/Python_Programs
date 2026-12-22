

# Input:- 10
# Output:- 1 3 5 7 9


class Iteration:

    def Display(self, no):

        if no <= 0:
            print("Invalid Input")
            return 1

        iCnt = 1
        while(iCnt <= no):
            if((iCnt % 2 ) != 0):
                print(f"{iCnt}  ",end="")

            iCnt += 1

        print()

class Program49:

    def main(self):

        No = int(input("Enter Number: "))

        iteration = Iteration()
        iteration.Display(No)

if __name__ == "__main__":
    program = Program49()
    program.main()
    