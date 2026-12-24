import matplotlib.pyplot as plt
import numpy as np

# grid() -> Hepls make plots easier to read by adding reference lines.

x = np.array([1,2,3,4,5])
y = np.array([6,7,8,9,10])

# .grid() -> display grid lines along both x and y axis by default.
# 'axis=' ccan be used to choose speific axis.
plt.grid(axis="x",
         linewidth=3,
         color="lightgray",
         linestyle="dashed")

plt.plot(x, y)
plt.show()
