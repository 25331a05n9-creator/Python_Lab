print("25331A05N9")
# power of a number
n=int(input("enter a number:"))
p=int(input("enter a number:"))
x=n**p
print("power of number:",x)
# to print even and odd
n=int(input("enter a number:"))
even=0
odd=0
for i in range(1,n+1):
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("count of even numbers:",even)
print("count of odd numbers:",odd)
