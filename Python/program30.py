


class Calculation:

    def Average(no1, no2, no3):
        return (no1 + no2 + no3) / 3


class Program30:

    def main(self):
        n1 = int(input("Enter Number: "))
        n2 = int(input("Enter Number: "))
        n3 = int(input("Enter Number: "))

        ans = Calculation.Average(n1, n2, n3)

        return ans

if __name__ == "__main__":
    obj = Program30()
    obj.main()