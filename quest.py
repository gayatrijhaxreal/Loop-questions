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

    """ Sum up to n terms """
sum = 0
for i in range(1, n + 1):
    sum += i
print(f"Sum of first {n} natural numbers is: {sum}")

"""- Factorial of a number"""
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n} is: {factorial}")

"""- Print the sum of all even & odd numbers in a range separately"""
even_sum = 0
odd_sum = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i
print(f"Sum of even numbers up to {n} is: {even_sum}")
print(f"Sum of odd numbers up to {n} is: {odd_sum}")

"""Print all the factors of a number"""
print(f"Factors of {n} are: ", end="")
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")

"""Accept a number and check if it a perfect number or not.

 A number whose sum of factors is equal to the number itself


 Ex - 6 = 1, 2, 3 = 6"""

factor_sum = 0
for i in range(1, n):
    if n % i == 0:
        factor_sum += i
if factor_sum == n:
    print(f"{n} is a perfect number.")
else:
    print(f"{n} is not a perfect number.")  

