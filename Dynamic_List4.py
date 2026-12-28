def Summation(Values):
        Sum = 0
        for x in Values:
            Sum = Sum + x

    # function should not print in same place
        print("Summation is : ", Sum)
        
def main():
    Data = []   # OR Data = list()
    Size = int(input("Enter Number of element's: "))
    
    print("Please Enter the element's: ")
    for i in range(Size):
        No = int(input())
        Data.append(No)
       
    Summation(Data)

if __name__ == "__main__":
    main()