import pandas as pd

# Read .csv files
#df = pd.read_csv("Pokemon.csv")

# prints a truncated(shortend) version of the complete dataset,
# along with index and the total number of row x columns.
#print(df)

# prints the complete dataset without truncating.
#print(df.to_string())
# -----------------------------------------------------------------------

# Read .json files
df = pd.read_json("pokedex.json")

#print(df)

print(df.to_string())
