import numpy as np

# Broadcasting allows Numpy to perform operations on arrays
# with different shapes by virtually expanding dimensions
# so they match the larger array's shape.

# The dimension have the same size
# OR
# One of the dimensions has the size of 1.

#array1 = np.array([[1, 2, 3, 4],
                   #[5, 6, 7, 8],
                   #[9, 10, 11, 12],
                   #[13, 14, 15, 16]])

#array2 = np.array([[1, 5],[2, 6],[3, 7],[4, 8]])

#print(array1.shape)
#print(array2.shape)

#print(array1 * array2)
# ---------------------------------------------------------------------
# Exercise 2

array1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
array2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])

print(array1.shape)
print(array2.shape)

print(array1 * array2)
