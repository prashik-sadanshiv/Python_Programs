

class Calculation:

    def Average(no1, no2):
        ans = (no1 + no2) / 2
        return ans


class Program29:

    def main(self):

        n1 = int(input("Enter number: "))
        n2 = int(input("Enter number: "))

        ans = Calculation.Average(n1, n2)

        return ans


if __name__ == "__main__":
    obj = Program29()
    print(obj.main())