import numpy as np

# Aggregate functions -> summarize data and typically return a single value.

array = np.array([[1, 2, 3, 4, 5],
                  [6, 7, 8, 9, 10]])

sum = np.sum(array)
print(sum)

mean = np.mean(array)
print(mean)

std_div = np.std(array) # Standard Deviation
print(std_div)

variance = np.var(array)
print(variance)

mini = np.min(array)
print(mini)

maxi = np.max(array)
print(maxi)

pos_min = np.argmin(array) # Position of min element
print(pos_min)

pos_max = np.argmax(array) # Position of max element
print(pos_max)

sum_col = np.sum(array, axis=0) # Sum column-wise
print(sum_col)

sum_row = np.sum(array, axis=1) # Sum row-wise
print(sum_row)
