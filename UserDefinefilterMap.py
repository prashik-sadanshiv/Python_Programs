def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1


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


def main():
    Data = [1,2,3,4,5,6]

    print("Input Data", Data)

    FData = list(filterX(CheckEven, Data))
    print("Data after filter", FData)

    Mdata = list(mapX(Increment, FData))
    print("Data after map : ", Mdata)


if __name__ == "__main__":
    main()