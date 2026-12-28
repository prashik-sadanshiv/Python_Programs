def Display(Name, Marks, Age):      #Bydefault all the function are generic in python
    print("Student Name: ", Name)
    print("Student Marks: ", Marks)
    print("Student Age: ", Age)
    print(f"Welcome {Name}, Your marks are {Marks} and your age is: {Age}\n ")
    
    
def main():
    Display(Age=34, Name="Rahul", Marks=97.45)
    # Display(Name="Pooja", Age=36, 90.45) -> NOT allowed
    

if __name__ == "__main__":
    main()
    