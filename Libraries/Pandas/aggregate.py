import pandas as pd

# aggregate functions -> reduces a collection of values into a
# single summary value used to summarize and analyze data.
# Often used with the groupby() function.

df = pd.read_csv("Pokemon.csv")

# Whole DataFrame

# (numeric_only=True) -> used to perform operations on numbers only,
# incase the DataFrame contains strings or characters as well.

# Mean -> average of numeric values. does not work on chars and strings
#print(df.mean(numeric_only=True))

# Sum
#print(df.sum(numeric_only=True))

# Minimum
#print(df.min(numeric_only=True))

# Maximum
#print(df.max(numeric_only=True))

# count -> Counting the number of elements
#print(df.count())

#----------------------------------------------------------------------------------

# Single Column

#print(df["Attack"].mean())

#print(df["Sp. Atk"].sum())

#print(df["Speed"].min())

#print(df["Defense"].max())

#print(df["HP"].count())

#-----------------------------------------------------------------------------------

# groupby() -> groups the different values into a common collection,
# and then returns an 'group object' to work with.

group = df.groupby("Type1")

print(group["Speed"].mean())
print(group.count())
