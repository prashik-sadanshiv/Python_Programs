def CheckEven(No):
    return (No % 2 == 0)

def main():
    Data = [1,2,3,4,5,6]
    
    print("Input Data list:", Data)
    
    FData = list(filter(CheckEven, Data))
    
    print("list After filter: ", FData)


if __name__ == "__main__":
    main()