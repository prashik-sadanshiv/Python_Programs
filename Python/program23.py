
import sys

def Addition(no1, no2):
    return no1 + no2

def main():

    no1 = int(input("Enter Number: "))
    no2 = int(input("Enter Number: "))

    ans = Addition(no1, no2)
    print("Addition is: ",ans)
    
if __name__ == "__main__":
    sys.exit(main())
    