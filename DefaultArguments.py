
def Area(Redius, PI):
    Result = None
    Result = PI * Redius * Redius
    return Result

def main():
    Ans = Area(10.5, 3.14)
    print("Area of Circle is:", Ans)
    
    Ans = Area(PI=3.14, Redius=10.5)
    print("Area of Circle is:", Ans)
    
    
if __name__ == "__main__":
    main()