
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

