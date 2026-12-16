#program to work with 1D array
print("25331A05N9")
import numpy as np
arr=np.array([10,20,30,40,50])
print(arr[0])
print(arr[3])
print(arr[1:])
print(arr[0:3])
arr=arr+5
print("Addition:",arr)
arr=arr*5
print("multiplication:",arr)
arr=arr-3
print("subtraction:",arr)
arr=arr/5
print("division:",arr)
arr=np.linspace(1,10,6)
print("linspace:",arr)
arr=np.arange(10)
print("arange:",arr)
arr=np.zeros(5)
print("zeros:",arr)
arr=np.ones(5)
print("ones:",arr)