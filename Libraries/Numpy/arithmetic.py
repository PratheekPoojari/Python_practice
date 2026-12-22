import numpy as np

#array = np.array([1.03, 2.65, 3.67])

# Scalar Arithmetic, works on per element basis.
#print(array + 1)
#print(array - 2)
#print(array * 3)
#print(array / 4)
#print(array ** 5)
# -----------------------------------------------------------------------
# Veccotrized math functions, applies math functions to entire array,
# without writing loops to do so.

#print(np.sqrt(array)) 
#print(np.round(array))
#print(np.floor(array))
#print(np.ceil(array))
#print(np.pi)
# ------------------------------------------------------------------------
# Exercise 1

#radii = np.array([1, 2, 3])

#area = np.pi * radii ** 2

#print(area)
# ------------------------------------------------------------------------
# Element wise Arithmetic

#array1 = np.array([1, 2, 3])
#array2 = np.array([4, 5, 6])

#print(array1 + array2)
#print(array1 - array2)
#print(array1 * array2)
#print(array1 / array2)
#print(array1 ** array2)
# -------------------------------------------------------------------------
# Comparision Operators

scores = np.array([91, 55, 100, 73, 82, 64])

is100 = scores == 100
isg60 = scores > 60
isl35 = scores <= 35

print(is100)
print(isg60)
print(isl35)

scores[scores < 60] = 0
print(scores)
