# Automated duplicate removal for Agile Data Science Activity 3.2
import pandas as pd

def remove_duplicates(df):
    return df.drop_duplicates().reset_index(drop=True)

if __name__ == "__main__":
    df = pd.read_csv("data/dataset.csv")

    cleaned_df = remove_duplicates(df)

    cleaned_df.to_csv("data/processed_dataset.csv", index=False)

    print("Original records:", len(df))
    print("Processed records:", len(cleaned_df))
    print("Duplicates removed:", len(df) - len(cleaned_df))
