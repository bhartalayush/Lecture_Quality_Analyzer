import pandas as pd


def create_dataframe(transcript_data):
    return pd.DataFrame(transcript_data)


def show_summary(df):
    print(df)

    print("\nTotal Segments:", len(df))

    long_pauses = df[df["pause_before"] > 1]

    print("Long Pauses:", len(long_pauses))
