#to print to fibonacci
#using iteration
print("25331A05N9")
def fibonacci(n):
    a = 0
    b = 1
    for i in range(n):
        print(a,end=" ")
        c = a+b
        a = b
        b = c
n = int(input("enter number of terms:"))
fibonacci(n)
#using recursion
def fibonacci(n):
    if n <= 1:
        return n
    return  fibonacci(n-1)+fibonacci(n-2)
n = int(input("\nenter number of terms:"))
for i in range(n):
    print(fibonacci(i),end= " ")