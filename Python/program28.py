import sys

class CheckNumber:

    def Maximum(no1, no2):
        if(no1 > no2):
            return no1
        else:
            return no2


class Program28:

    def main(self):
        n1 = int(input("Enter Number: "))
        n2 = int(input("Enter Number: "))

        ans = CheckNumber.Maximum(n1, n2)
        print(ans)

if __name__ == "__main__":
    obj = Program28()
    obj.main()