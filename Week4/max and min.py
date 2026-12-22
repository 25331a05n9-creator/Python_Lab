# to display minimum and maximum
print("25331A05N9")
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
if a>=b and a>=c:
    print("maximum is:",a)
elif b>=a and b>=c:
    print("maximum is:",b)
else:
    print("maximum is:",c)
if a<=b and a<=c:
    print("minimum is:",a)
elif b<=a and b<=c:
    print("minimum is:",b)
else:
    print("minimum is:",c)
