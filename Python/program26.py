
import sys

class Program26:

    @staticmethod
    def Addition(a, b):
        return a + b

    def Largest_number(a, b):
        if a > b:
            return a
        else:
            return b
        
    def main():

        n1 = int(input("Enter Number: "))
        n2 = int(input("Enter Number: "))

        ans = Program26.Addition(n1, n2)
        print("Addition is: ",ans)

        large_no = Program26.Largest_number(n1, n2)
        print("Large Number : ", large_no)


if __name__ == "__main__":
    obj = Program26
    obj.main()
    