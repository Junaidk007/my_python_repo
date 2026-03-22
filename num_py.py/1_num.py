# importing numpy library
import numpy as np

# making 2D array
myarr = np.array([[2,3,5,7],
                  [3,5,7,9],
                  [7,9,0,1]])
print(myarr)

# to know no.of rows and column
print(myarr.shape)
# to know memory usage
print(myarr.dtype)
# to see elements of array of 2D 
print(myarr[0,1])
print(myarr[1,3])
# to see the total element
print(myarr.size)

arr = np.arange(9)
arr1 = arr.reshape(3,3)
print(arr)
print(arr1)
# to transpose array
print("\n",arr1.T)

# operations on array

ar1 = np.array([[2,3,4],
                [7,9,0]])

ar2 = np.array([[1,8,6],
                [5,2,6]])

# for sum of 2 array
print('\nsum of ar1 and ar2\n',ar1+ar2)
# for multiplication
print('\nmuktiplication of ar1 and ar2\n',ar1*ar2)
# for square root of  array
print('\nsquare root of ar1\n',np.sqrt(ar1))