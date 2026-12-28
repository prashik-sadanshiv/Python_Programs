

def ChkDivBy3():

    No = int(input("Enter Number: "))

    if ((No % 3 == 0) and (No % 5 == 0)):
        print("divisible by 3 and 5")
    else:
        print("Not divisible.")

ChkDivBy3()
