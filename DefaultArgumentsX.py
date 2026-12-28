
def Area(Redius, PI=3.14):
    Result = None
    Result = PI * Redius * Redius
    return Result

def main():
    Ans = Area(10.5)
    print("Area of Circle:",Ans)
    
    Ans = Area(10.5, 7.5)
    print("Area of Cirlce:",Ans)
    
    Ans = Area(PI=7.5, Redius=10.5)
    print("Area of Circle:",Ans)
    
if __name__ == "__main__":
    main()