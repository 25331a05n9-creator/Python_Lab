# To calculate compound interest
print("25331A05N9")
p = int(input("Enter principal amount = "))
r = int(input("Enter rate of interest = "))
t = int(input("Enter time = "))
ci = p * (1 + r/100)**t - p
print("Compound interest =", ci)