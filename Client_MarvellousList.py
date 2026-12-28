
import MarvellousList
        
def main():
    Data = []   # OR Data = list()
    Size = int(input("Enter Number of element's: "))
    
    print("Please Enter the element's: ")
    for i in range(Size):
        No = int(input())
        Data.append(No)
       
    Ans = MarvellousList.Summation(Data)
    print("Summation is: ", Ans)

if __name__ == "__main__":
    main()