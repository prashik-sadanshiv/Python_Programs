def Display(Name, Marks, Age):      #Bydefault all the function are generic in python
    print("Student Name: ", Name)
    print("Student Marks: ", Marks)
    print("Student Age: ", Age)
    print(f"Welcome {Name}, Your marks are {Marks} and your age is: {Age}\n ")
    

def main():
    Display(34, "Rahul", 97.45)
    

if __name__ == "__main__":
    main()
    