#program to work with 2D array
print("25331A05N9")
import numpy as np
array1=np.array([[1,4,3],[4,3,6]])
array2=np.array([[1,3,2],[9,7,8]])
print("addition:",array1+array2)
print("multipilication:",array1*array2)
print("shape:",array1.shape)
print("size:",array2.size)
print("ndim:",array1.ndim)
print("subtraction:",array1-array2)
print("matrix multipilcation:",array1 @ array2.T)