import matplotlib.pyplot as plt
import numpy as np

x = np.array([1024, 2563, 1254, 5263])
y1 = np.array([254, 365, 698, 896])
y2 = np.array([758, 695, 358, 256])
y3 = np.array([958, 295, 558, 156])

plt.title("Class Size", fontsize=20,
                        family="Arial",
                        fontweight="bold",
                        color="#2d4cfc")

plt.xlabel("Year", fontsize=20,
                   family="Arial",
                   fontweight="bold",
                   color="#2dbefc")

plt.ylabel("Students", fontsize=20,
                   family="Arial",
                   fontweight="bold",
                   color="#2dbefc")

# Customizes the display of values along x, y or both axis.
plt.tick_params(axis="both",
                colors="#2dbefc")

plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3)

# Makes it so that only the values of x axis are shown, with no in-between values.
plt.xticks(x)

plt.show()
