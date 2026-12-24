import matplotlib.pyplot as plt
import numpy as np

x = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) # Hours studied
y = np.array([55, 60, 65, 62, 68, 70, 75, 78, 82, 85, 87]) # Grade

x1 = np.array([1, 5, 8, 6, 4, 3, 7, 2, 2, 3, 9]) # Hours studied
y1 = np.array([50, 58, 65, 70, 72, 78, 83, 88, 92, 95, 97]) # Grade

# 'alpha=' -> transparancy of the scatter points.
# 's=' -> size of scatter points
plt.scatter(x, y, color="skyblue",
                  alpha= 0.6,
                  s=100,
                  label="Class A")

plt.scatter(x1, y1, color="red",
                  alpha= 0.6,
                  s=100,
                  label="Class B")

plt.title("Test Sccore")
plt.xlabel("Hours Studied")
plt.ylabel("Grade")

plt.legend()
plt.show()
