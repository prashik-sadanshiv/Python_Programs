# Procegeral programming due to def 
def Addition(No1, No2):       
    Result = None
    Result = No1 + No2
    return Result

def main():
    Ans = None
    Ans = Addition(10, 11)
    print(f"Addition is: {Ans}")
    
    Ans = Addition(10.3, 11.5)
    print(f"Addition is: {Ans}")
    
    Ans = Addition("Jay", "Ganesh")
    print(f"Addition is: {Ans}")
    
    

if __name__ == "__main__":
    main()