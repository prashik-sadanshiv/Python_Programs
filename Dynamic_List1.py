
# def main():
#     Data = []   # OR Data = list()
#     Size = int(input("Enter Number of element's: "))
    
#     print("Please Enter the element's: ")
#     for i in range(Size):
#         No = int(input())
#         Data.append(No)
        
#     print("Your Entered data: ", Data)
        

# if __name__ == "__main__":
#     main()

def main():
    Data = []
    No = int(input("Enter the Number you want to take: "))

    print("Enter the number: ")
    for i in range(No):
        no = int(input())
        Data.append(no)

    print("Element's that you entered: ", Data)

if __name__ == "__main__":
    main()