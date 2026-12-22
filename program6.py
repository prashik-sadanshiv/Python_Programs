



# n = int(input("Enter a number: "))

# a , b = map(int, input("Enter two number: ").split())

# nums = list(map(int, input("Enter numbers: ").split()))

# print(n)
# print(a, b)
# print(nums)


# Handling invalid input
# try:
#     n = int(input("Enter a number: "))
# except ValueError:
#     print("Invalid input! Please enter an integer.")



# Keep asking until valid
# while True:
#     try:
#         n = int(input("Enter an Intege: "))
#         break
#     except ValueError:
#         print("Invalid Input, try again")




# n = int(input("Enter a number: "))
# if n % 2 == 0 and n > 0:
#     print("Positive even")
# elif n % 2 == 0 and n < 0:
#     print("Negative even")
# else:
#     print("Odd Number")




# age = int(input("Enter a number: "))
# if age >= 18 and age <= 60:
#     print("Eligible")
# else:
#     print("Not Eligible")




# nums = list(map(int, input("Enter a numbers: ").split()))

# even = [x for x in nums if x % 2 == 0]
# positives = [x for x in nums if x > 0]

# print(even)
# print(positives)


def parse_dict(s):
    d = {}
    for pair in s.split():
        k, v = pair.split(":")
        d[k] = int(v)
    return d
    

# d = parse_dict(input())
# print("age" in d)

d = parse_dict(input())
print(d.get("age", 0) > 18)

