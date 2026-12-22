


# check wheather number is perfect number of not

class Arithamatic:

    def CheckPerfectNumber(self, no):

        iSum = 0
        iCnt = 1
        while(iCnt < int((no/2) + 1)):

            if(no % iCnt) == 0:
                iSum = iSum + iCnt

            iCnt += 1

        if(iSum == no):
            return True
        else:
            return False


class Program64:

    def main(self):

        No = int(input("Enter Number: "))
        arithamatic = Arithamatic()

        Result = arithamatic.CheckPerfectNumber(No)

        if(Result == True):
            print(f"{No} is the perfect Number")
        else:
            print(f"{No} is not the perfect Number")


if __name__ == "__main__":
    program = Program64()
    program.main()