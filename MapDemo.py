def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6]
    
    print("Input Data list:", Data)
    
    FData = list(filter(CheckEven, Data))
    
    print("list After filter:", FData)
    
    MData = list(map(Increment, FData))
    
    print("list After Map:", MData)


if __name__ == "__main__":
    main()