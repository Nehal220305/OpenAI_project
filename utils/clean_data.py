# utils/clean_data.py

import pandas as pd

def clean_data(raw_data):
    df = pd.DataFrame(raw_data)
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)
    return df
