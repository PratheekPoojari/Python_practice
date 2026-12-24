import matplotlib.pyplot as plt
import numpy as np

x = np.array([1024, 2563, 1254, 5263])
y1 = np.array([254, 365, 698, 896])
y2 = np.array([758, 695, 358, 256])
y3 = np.array([958, 295, 558, 156])

# 'marker=' -> the identifiers at each point of the graph.
# This can be set to various shapes, like dots, circles, '+', triangles, etc...
# 'markersize=' -> decides the size of markers. can be shortend to 'ms'
# 'markerfacecolor=' -> used to set the color of the markers. can be shortend to 'mfc'
# 'markeredgecolor=' -> sets the color of the edges of the markers.
# 'linestyle=' -> sets the pattern for the lines connecting the markers, can be set to 'none' as well.
# 'linewidth=' -> sets the line thickness.
# 'color=' -> sets the color of the line 

#plt.plot(x,y1, marker="o",
               #markersize=15,
               #markerfacecolor="red",
               #markeredgecolor="green",
               #linestyle="dotted",
               #linewidth=3,
               #color="gray")

# Passing arguments as Dict Unpacking, this will be treated as default value.
# To give custom values, delete the standard one, and assign custom ones.
graphic = {
        "marker": "o",
        "markersize": 15,
        "markerfacecolor": "red",
        "markeredgecolor": "green",
        "linestyle": "dotted",
        "linewidth": 3
        }

plt.plot(x, y1, color="red", **graphic)

plt.plot(x, y2, color="blue", **graphic)

plt.plot(x, y3, color="green", **graphic)
plt.show()
