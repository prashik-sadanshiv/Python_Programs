
from DefaultArugments import cArea, rArea, sArea

def main():

    # Redius = int(input("Enter the redius: "))
    # CirecArea = cArea(Redius)
    # print("Area of Circle is: ", CirecArea)


    # length = int(input("Enter the length: "))
    # SquarArea = sArea(length)
    # print("Area of Square is: ", SquarArea)


    length, width = map(int, input("Enter the length and with with comman seperate: ").split(","))
    RecArea = rArea(length, width)
    print("Area is: ", RecArea)

if __name__ == "__main__":
    main()