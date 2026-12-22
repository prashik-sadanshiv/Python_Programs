

# Input: 4
# Output: 1 * 2 * 3 * 4 *



class DisplayPattern:


    def Pattern(self, no):

        if no <= 0:
            print("Invalid Input")
            return 1

        iCnt = 1
        while(iCnt <= no):

            print(f"{iCnt}  *   ",end="")
            iCnt += 1

        print()

class Program47:

    def main(self):

        Number = int(input("Enter Number: "))

        displayPatten = DisplayPattern()
        displayPatten.Pattern(Number)

if __name__ == "__main__":
    program = Program47()
    program.main()


