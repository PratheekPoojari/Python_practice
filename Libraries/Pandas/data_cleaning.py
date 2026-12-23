from numpy import float64
import pandas as pd

# Data CLeaning = the process fixing/removing:
# incomplete, irrelevent, incorrect data. 

df = pd.read_csv("Pokemon.csv")

# deleting columns.
#new_df = df.drop(columns=["Speed"])

#print(new_df)

#-----------------------------------------------------------------------------

# Handle missing data
# .dropna(subset=[]) -> drops the rows with empty,
# not available values of the columns placed in the subset list
# Note: " " -> is not empty or N/A, hence it won't work.
#new_df = df.dropna(subset=["Type2"])

#print(new_df.to_string())

# .fillna({"Column_Name": Value})
#new_df = df.fillna({"Type2": "None"})

#print(new_df)

#------------------------------------------------------------------------------

# Fix inconsistent data
# .replace({"Column_name": Value})
#df["Type1"] = df["Type1"].replace({"Grass": "GRASS",
                                 # "Fire": "FIRE",
                                 # "Water": "WATER"})

#print(df.to_string())

#-------------------------------------------------------------------------------

# Standardize Text

#df["Name"] = df["Name"].str.lower()

#print(df.to_string())

#-------------------------------------------------------------------------------

# Fix data types

#df["Attack"] = df["Attack"].astype(float64)

#print(df)

#-------------------------------------------------------------------------------

# Remove duplicate Values

df = df.drop_duplicates()

print(df.to_string())
