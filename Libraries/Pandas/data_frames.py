import pandas as pd

# Data Frame -> A tabular data strucutre with rows and columns. 
# 2 Dimensional, similar to Excel spreadsheets.

data = {
        "Name": ["Batman", "Iron Man", "Thor", "Hulk"],
        "Age": [40, 45, 2500, 40]
        }
# DataFrame shortend to 'df'.
df = pd.DataFrame(data, index=["Macho", "Genius", "Point Break", "Strongest"])

#print(df)

# Access the specific row via label
#print(df.loc["Strongest"])

# Access the specific row via index
#print(df.iloc[1])

# Add a new column
df["Power"] = ["Rich", "Tech_Trillionare", "Odin_Force", "Pure_Fkn_Rage"]

#print(df)

# Add a new row(s)
new_rows = pd.DataFrame([{"Name": "Loki", "Age": 2400, "Power": "Magic"},
                         {"Name": "Captain America", "Age": 125, "Power": "Super_Serum"},
                         {"Name": "Superman", "Age": 30, "Power": "Kryptonian"}], 
                        index=["Illusion", "Courage", "Good_Will"])

df = pd.concat([df, new_rows])

print(df)
