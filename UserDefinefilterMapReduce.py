def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Addition(A, B):
    return A + B

def filterX(Task, elements):
    Result = [] # or list()

    for no in elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result


def mapX(Task, elements):
    Result = []

    for no in elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result

def reduceX(Task, elements):
    Ret = 0
    
    for no in elements:
        Ret = Task(Ret, no)

    return Ret


def main():
    Data = [1,2,3,4,5,6]

    print("Input Data", Data)

    FData = list(filterX(CheckEven, Data))
    print("Data after filter", FData)

    Mdata = list(mapX(Increment, FData))
    print("Data after map : ", Mdata)

    RData = reduceX(Addition, Mdata)
    print("Data after reduce: ", RData)


if __name__ == "__main__":
    main()