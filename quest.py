"""- Accept an integer and Print hello world n times """
n = int(input("Enter a number: "))
for i in range(n):
    print("Hello World")

"""Print natural number up to n"""
for i in range(1, n + 1):
    print(i)
"""- Reverse for loop. Print n to 1 """
for i in range(n, 0, -1):
    print(i)
"""Take a number as input and print its table"""
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")