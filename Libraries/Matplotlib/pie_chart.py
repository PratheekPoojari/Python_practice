import matplotlib.pyplot as plt
import numpy as np

categories = ["Freshmen", "Sophmores", "Juniors", "Seniors"]
values = np.array([300, 250, 275, 225])
colors = ["red", "gray", "gold", "green"]

# '.pie()' -> takes in numerical values and 'labels=', to name the parts.
# 'explode=' -> seperates the pie from the rest of the chart, depending on the value set.
# 'startangle=' -> rotates the chart by the specified degrees.
plt.pie(values, labels=categories,
                autopct="%1.1f%%",
                colors=colors,
                explode=[0, 0, 0.5, 0],
                shadow=True,
                startangle=180)

plt.title("Simple College")

plt.show()
