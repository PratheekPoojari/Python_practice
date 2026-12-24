import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])

figure, axes = plt.subplots(2, 2)

axes[0, 0].plot(x, np.log(x), color="red")
axes[0, 0].set_title("Log(x)")

axes[0, 1].plot(x, x**2, color="cyan")
axes[0, 1].set_title("X Squared")

axes[1, 0].plot(x, np.sin(x), color="yellow")
axes[1, 0].set_title("Sin(x)")

axes[1, 1].plot(x, np.cos(x), color="purple")
axes[1, 1].set_title("Cosin(x)")

plt.tight_layout()
plt.show()
