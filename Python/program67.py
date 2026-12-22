

# let's try to check another way for check Prime number


class Arithamatic:

    def CheckPrime(self, no):

        iSum = 0
        for iCnt in range(1, int((no / 2) + 1)):

            if((no % iCnt) == 0):
                iSum += iCnt

        if(iSum == 1):
            return True
        else:
            return False


class Program64:

    def main(self):

        No = int(input("Enter Number: "))
        arithamatic = Arithamatic()

        Result = arithamatic.CheckPrime(No)

        if(Result == True):
            print(f"{No} is the prime Number")
        else:
            print(f"{No} is not the prime Number")


if __name__ == "__main__":
    program = Program64()
    program.main()