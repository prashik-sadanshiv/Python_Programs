

def Minimum(no1, no2, no3):

    if((no1 < no2) and (no1 < no3)):
        return no1
    elif((no2 < no3) and (no2 < no1)):
        return no2
    else:
        return no3


class Program31:

    def main(self):

        n1 = int(input("Enter Number: "))
        n2 = int(input("Enter Number: "))
        n3 = int(input("Enter Number: "))

        print(Minimum(n1, n2, n3))


if __name__ == "__main__":
    obj = Program31()
    obj.main()
