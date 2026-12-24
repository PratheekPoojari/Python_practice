import matplotlib.pyplot as plt
import numpy as np

categories = ["Grains", "Fruit", "Vegetables", "Protiens", "Dairy", "Sweets"]
values = np.array([4, 3, 3, 5, 3, 1])

# .bar() -> used to create a bar graph(vertical bars)
#plt.bar(categories, values, color="lightgreen")

# .barh() -> used to create a horizontal bar graph
plt.barh(categories, values, color="lightgreen")

plt.title("Daily COnsumption")
plt.xlabel("Food")
plt.ylabel("Quantity")

plt.show()
