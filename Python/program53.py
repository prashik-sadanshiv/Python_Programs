
# input: check whether it is divisible by 3 and 5 or not

# ---------------------------------------------------------
            # Operation and (&&)
# ---------------------------------------------------------
# Result1         Result2                     Final Result
    # True            True                        True
    # True            False                       False
    # False           True                        False
    # False           False                       False
# --------------------------------------------------------------


class ArithematicLogical:


    def CheckDivisibility(self, no):

        if((no % 3) == 0 and (no % 5) == 0):
            return True
        else:
            return False

class Program52:

    def main(self):

        No = int(input("Enter Number: "))

        arithematicLogical = ArithematicLogical()
        bResult = arithematicLogical.CheckDivisibility(No)
        if bResult == True:
            print(f"{No} is divisible")
        else:
            print(f"{No} is not divisible")
            

if __name__ == "__main__":
    program = Program52()
    program.main()
    