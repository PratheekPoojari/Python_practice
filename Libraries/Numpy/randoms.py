import numpy as np

# Integer Values

# default seed is set by numpy.
# we can also set a custom seed value.
#rng = np.random.default_rng(seed=1)

# generates random integers given range.
# kewywords aren't necessary, but are more readable.
#print(rng.integers(low=1, high=7))

# Stores 3 random integers in a one-dimensional array
#print(rng.integers(1, 101, size=3))

# Stores 6 random numbers in an array of 3 rows and 2 columns
#print(rng.integers(1, 1001, size=(3,2)))

# -----------------------------------------------------------------------------

# Floating point values

#np.random.seed(seed=1)

# outputs a random floating point number between 0 and 1 by default.
#print(np.random.uniform(low=-1, high=1, size=(3, 2)))

# ------------------------------------------------------------------------------

# SHuffling and array

rng = np.random.default_rng()

#array = np.array([1, 2, 3, 4, 5])
#rng.shuffle(array)

#print(array)

fruits = np.array(["Apple", "Orange", "Banana", "Coconut", "Pineapple"])
fruit = rng.choice(fruits, size=(3, 3))
print(fruit)
