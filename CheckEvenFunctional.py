# CheckEven = lambda No : True if No % 2 == 0 else False
CheckEven = lambda No : (No % 2 == 0)

Result = CheckEven(11)

if Result:
    print("It is Even Number.")
else:
    print("It is Odd Number.")
