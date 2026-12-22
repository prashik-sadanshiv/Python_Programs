

# this is nothing but sequencial way to work on digit's

class Program68:

    def main(self):

        iNo = 2345

        print(f"Number is {iNo}")       # 2345

        print(iNo % 10)                 # 5
        iNo = int(iNo / 10)                  # 234

        print(f"Number is {iNo}")       # 234

        print(iNo % 10)                 # 4
        iNo = int(iNo / 10)                  # 23

        print(f"Number is {iNo}")       # 23

        print(iNo % 10)                 # 3
        iNo = int(iNo / 10)                  # 2

        print(f"Number is {iNo}")       # 2

        print(iNo % 10)                 # 2
        iNo = int(iNo / 10)                  # 0

        print(f"Number is {iNo}")       # 0


if __name__ == "__main__":
    program = Program68()
    program.main()
