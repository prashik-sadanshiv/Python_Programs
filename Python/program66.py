


# let's optimize the previouse code bit more




# check wheather number is perfect number or not using for loop

class Arithamatic:

    def CheckPerfectNumber(self, no):

        iSum = 0
        for iCnt in range(1, int((no/2) + 1)):
            
            if((no % iCnt) == 0):
                iSum += iCnt

        # We can directly return the comparisen 
        return (iSum == no)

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