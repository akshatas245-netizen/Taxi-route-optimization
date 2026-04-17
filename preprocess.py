import pandas as pd

df = pd.read_csv("Travel_Times - Paris.csv")

print(df.columns)

# Select only needed columns
df = df.iloc[:, [1, 3, 5]]

df.columns = ["source", "destination", "time"]

def clean_time(t):
    return int(str(t).split()[0])

df["time"] = df["time"].apply(clean_time)

print(df.head())

df.to_csv("processed_data.csv", index=False)