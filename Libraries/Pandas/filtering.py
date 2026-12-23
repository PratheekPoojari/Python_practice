import pandas as pd

# Filtering -> selecting rows that mathc a certain condition

df = pd.read_csv("Pokemon.csv")

#attack = df[df["Attack"] >= 75]
#print(attack[["Name", "Attack"]])

#water = df[(df["Type1"] == "Water") | 
#           (df["Type2"] == "Water")]
#print(water)

fire_fly = df[(df["Type1"] == "Fire") & 
              (df["Type2"] == "Flying")]

print(fire_fly)
