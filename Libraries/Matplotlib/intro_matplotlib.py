import matplotlib.pyplot as plt
import numpy as np

#print(plt.__version__)

x = np.array([2023, 2024, 2025, 2026])

y = np.array([15, 25, 20, 35])

# .plot() -> first argument is for x-axis, second argument is for y-axis.
# If only one argument is passed, then it is plotted along y-axis. 
# The default behaviour for x-axis, when a single argument is passed, is to start at 0,
# and plot the values of the argument passed at the points incremented by 1(0,1,2,3,etc...)
plt.plot(x, y)
# .show() -> displays the graphs.
plt.show()
