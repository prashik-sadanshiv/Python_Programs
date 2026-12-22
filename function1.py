

No1 = 10
No2 = 11

Ans = 0

Ans = No1 + No2
print("Addition is:",Ans)

print(id(Ans))

print(type(Ans))

def Addition(a, b):
    Ans = a + b
    return Ans

Addition(id(No1), id(No2))
