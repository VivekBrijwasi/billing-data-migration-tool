import pandas as pd

def clean_data(df):

    # Remove rows with missing name or email
    df = df.dropna(subset=["name", "email"])

    # Fill missing subscription with 'basic'
    if "subscription" in df.columns:
        df["subscription"] = df["subscription"].fillna("basic")

    # Remove duplicate rows
    df = df.drop_duplicates()

    return df