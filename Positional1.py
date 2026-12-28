def Display(Name, Marks, Age):      #Positional Argument
    print("Student Name: ", Name)
    print("Student Marks: ", Marks)
    print("Student Age: ", Age)
    print(f"Welcome {Name}, Your marks are {Marks} and your age is: {Age}\n ")
    

def main():
    Display("Rahul", 87.90, 34)
    Display("Pooja", 90.45, 32)

if __name__ == "__main__":
    main()
    