

def Addition(a, b):
    return a + b


def callingAddition():
    a = int(input("Enter a number: "))
    b = int(input("Enter a number: "))
    result = Addition(a, b)
    print(f"Addition is: ",result)

callingAddition()