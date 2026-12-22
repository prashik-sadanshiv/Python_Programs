class Arithmatic:

    @staticmethod
    def Addition(no1, no2):
        return no1 + no2

class Program24:

    def main():
        value1 = int(input("Enter Number: "))
        value2 = int(input("Enter Number: "))

        ans = Addition(value1, value2)      # Business Logic 
        return ans

if __name__ == "__main__":
    obj1 = Program24
    print(obj1.main())