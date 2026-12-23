import pandas as pd

#df = pd.read_csv("Pokemon.csv")

#print(df.to_string())

# Selection by column(s)
#print(df["Name"].to_string())
#print(df["Attack"].to_string())
#print(df[["Name", "Generation", "Type1"]].to_string())

# Selection ny row(s)
#print(df.loc[0])

# Sets the 'Name' column as the index.
df = pd.read_csv("Pokemon.csv", index_col="Name")

#print(df)
#print(df.loc["Charizard"])

# Selects only specified columns of the particular row.
#print(df.loc["Pikachu", ["Attack", "Speed"]])

#print(df.loc["Bulbasaur": "Mew"].to_string())

# Select by index, [start:end:step, start:end] -> the 2nd argument is for columns.
#print(df.iloc[0:152:2, 0:7])

# Search from user input
pokemon = input("Enter a Pokemon name: ").strip().title()

try:
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")
