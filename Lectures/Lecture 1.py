# NUMPY BASICS

import numpy as np

# creating arrays ussing numpy
## creating 1-D array
arr_1d = np.array([1, 2, 3, 4, 5])
print("1-D Array:")
print(arr_1d)
## creating 2-D array
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2-D Array:")
print(arr_2d)
## multi dimensional array
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("3-D Array:")
print(arr_3d)

# zeros
arr_zeros = np.zeros((3, 4))
print("Array of Zeros:")
print(arr_zeros)
# ones
arr_ones = np.ones((3, 4))
print("Array of Ones:")
print(arr_ones)
# full
arr_full = np.full((3, 4), 7)
print("Array of Full:")
print(arr_full)

# creating sequences of numbers
# testing