from functools import reduce

CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No + 1

Addition = lambda A, B : A + B

def main():
    Data = [1,2,3,4,5,6]
    
    print("Input Data list:", Data)
    
    FData = list(filter(CheckEven, Data))       # we asking to go CheckEven funtion and take Data as argument
    
    print("list After filter: ", FData)
    
    MData = list(map(Increment, FData))
    
    print("list After Map:", MData)

    RData = reduce(Addition, MData)
    
    print("After Reduce:", RData)

if __name__ == "__main__":
    main()