import pandas as pd

def load_data():
    df = pd.read_csv("Travel_Times - Paris.csv")

    # Just take first 3 usable columns
    df = df.iloc[:, :3]

    df.columns = ["source", "destination", "time"]

    # Convert time safely
    df["time"] = pd.to_numeric(df["time"], errors='coerce')

    df = df.dropna()

    # 🔥 IMPORTANT check
    if df.empty:
        print("❌ Dataset became empty after cleaning!")
        exit()

    print("✅ Clean dataset:")
    print(df.head())

    return df