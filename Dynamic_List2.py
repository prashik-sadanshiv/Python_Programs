def Summation(Values):
    print(f"Values from the Summation function: ", Values)
    
    
def main():
    Data = []   # OR Data = list()
    Size = int(input("Enter Number of element's: "))
    
    print("Please Enter the element's: ")
    for i in range(Size):
        No = int(input())
        Data.append(No)
        
    Summation(Data)        

# double underscore mean dandar or starter where program start
if __name__ == "__main__":
    main()