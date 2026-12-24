import matplotlib.pyplot as plt
import numpy as np

# np.random.normal(loc=, scale=) -> ccalls in for random values,
# from a normal distribution centred around 80(loc=80).
# 'scale=' -> standard deviation/spread. 
# Indicates how far the values are going to be from the centre.
# 'size=' -> total number of random data to be generated.
scores = np.random.normal(loc=80, scale=10, size=100)

# np.clip(object, lower_limit, Upper_limit)
# if the value is lower than the lower limit, it is set to lower limit
# if the value is higher than upper_limit, it is set to upper limit
scores = np.clip(scores, 0, 100)

plt.hist(scores, bins=10,
                 color="red",
                 edgecolor="black")

plt.title("Exam Scores")
plt.xlabel("Score")
plt.ylabel("# of Students")

plt.show()
