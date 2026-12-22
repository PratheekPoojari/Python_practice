import numpy as np

# Filtering -> Refers to the process of selecting elements
#              from an array that match a given condition.

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                 [39, 22, 15, 99, 18, 19, 20, 21]])

# boolean indexing -> flattens the original array into a single dimensional array.
teenagers = ages[ages <= 18]
print(teenagers)

# & -> represents 'and' logical operator, as Numpy uses 'C' style arrays
adults = ages[(ages > 18) & (ages < 65)] 
print(adults)

seniors = ages[ages >= 65]
print(seniors)

evens = ages[ages % 2 == 0]
print(evens)

odds = ages[ages % 2 != 0]
print(odds)

# np.where(condition, np.array, fill_value) -> helps maintain the original shape of the array.
# fill_value -> can be o, -1, np.nan, or anything of your choosing. Used to replace the values
# in the array that do not satisfy the condition.
adults1 = np.where(ages >= 18, ages, 0)
print(adults1)
