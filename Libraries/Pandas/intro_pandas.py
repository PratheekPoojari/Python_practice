import pandas as pd

# Pandas -> Panel Dataset

#print(pd.__version__)

# Series = A Pandas 1-dimensional labeled array that can hold any data type
#          It is like a single column in a 'Spreadsheet'.

#data = [100, 102, 104]

#series = pd.Series(data)

# Prints the elements of the list line by line, with index 
# starting at 0 by default and increments by 1.
# Also prints the data type of the elements(meta data) as dtype: <data type>.
# If there is more than one type of data, the 'dtype' is shown as 'object'.

#print(series)
# -----------------------------------------------------------------------------

# Indexing via '.loc[]' and '.iloc[]'

#data = [123.987, 34.56789, 2.98]


# 'index' -> used to assign custom labels to the Series.
# It can take various types of data as input, from lists,
# numbers, characters and even other Series.
#series = pd.Series(data, index=["a", "b", "c"])

#print(series)

# .loc[] -> 'location', access series elements by label.
#series.loc["a"] = 200.0

#print(series.loc["a"])

# .iloc -> index location, access series elements by index values.
#print(series.iloc[0])
#---------------------------------------------------------------------------------

# Filtering

#data = [100, 203, 104, 564, 243, 675]

#series = pd.Series(data, index=["a", "b", "c", "d", "e", "f"])

#print(series[series <= 200])

calories = {
        "Day 1": 2000,
        "Day 2": 2750,
        "Day 3": 2500
        }

# Uses the 'Keys' of Dictionary as the labels by default.
series = pd.Series(calories)

#series.loc["Day 3"] += 500

print(series[series >= 2500])
