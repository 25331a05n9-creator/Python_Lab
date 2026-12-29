#to print factorial
#without recursion
print("25331A05N9")
def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact*i
    print("factorial:",fact)
n = int(input("enter a number:"))
factorial(n)
#with recursion
def recursivefactorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * recursivefactorial(n-1)
n = int(input("enter a number:"))
if n<0:
    print("factorial is not possible:")
else:
    print("factorial=", recursivefactorial(n))