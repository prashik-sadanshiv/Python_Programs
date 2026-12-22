
#Input: 5
#Output: 15


class Arithmatic:

    def Summetion(self, no):

        iSum = 0
        for iCnt in range(1, no+1):
            iSum = iSum + iCnt

        return iSum

class Program50:

    def main(self):

        No = int(input("Enter Number: "))

        arithmatic = Arithmatic()
        iTotal = arithmatic.Summetion(No)

        print("Summetion is: ",iTotal)


if __name__ == "__main__":
    program = Program50()
    program.main()
