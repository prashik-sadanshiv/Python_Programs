

# Input: 5
# Output: 5 4 3 2 1


class Iteration:

    def Display(self, no):

        if no <= 0:
            print("Invalid Input..")
            return 1

        iCnt = no
        while(iCnt >= 1):   
            print(f"{iCnt}  ",end="")

            iCnt -= 1

        print()


class Program48:

    def main(self):

        No = int(input("Enter Number: "))

        iteration = Iteration()
        iteration.Display(No)

if __name__ == "__main__":

    program = Program48()
    program.main()
