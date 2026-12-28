

def main():
    Data = []   # OR Data = list()
    Size = int(input("Enter Number of element's: "))
    
    print("Please Enter the element's: ")
    for i in range(Size):
        No = int(input())
        Data.append(No)
        
    Sum = 0
    
    for x in Data:
        Sum = Sum + x

    print("Summation is : ", Sum)
        

if __name__ == "__main__":
    main()