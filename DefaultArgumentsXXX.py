
def Area(Redius = 10.5, PI = 3.14): #Error Position of the argument is important 
    Result = None
    Result = PI * Redius * Redius
    return Result

def main():
    Ans = Area()
    print("Area of Circle:",Ans)
    
    Ans = Area(20.5)
    print("Area of Cirlce:",Ans)
    
    Ans = Area(20.5, 7.5)
    print("Area of Circle:",Ans)
    
if __name__ == "__main__":
    main()