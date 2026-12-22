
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
            print(f"{no} is divisible")
        else:
            print(f"{no} is not divisible")


class Program52:

    def main(self):

        No = int(input("Enter Number: "))

        arithematicLogical = ArithematicLogical()
        arithematicLogical.CheckDivisibility(No)


if __name__ == "__main__":
    program = Program52()
    program.main()
    