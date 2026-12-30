# To print prime or not

# Without recursion
print("25331A05N9")

def prime(n):
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            count += 1

    if count == 2:
        print("prime number")
    else:
        print("not a prime number")

n = int(input("enter a number:"))
prime(n)


# With recursion
def recursiveprime(n, i=2):
    if n <= 1:
        return False

    if i > n//2:
        return True

    if n % i == 0:
        return False

    return recursiveprime(n, i+1)

n = int(input("enter a number:"))

if recursiveprime(n):
    print("prime number")
else:
    print("not a prime number")