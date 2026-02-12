import pandas as pd

def transform_data(df):
    df_clean = df.dropna(subset=['Amount'])
    df_clean = df_clean[df_clean['Amount'] >= 0]

    df_clean['Date'] = df_clean['Date'].astype(str)
    df_clean['Month'] = df_clean['Date'].str[:7]

    # STRICT anomaly rule (business threshold example)
    MAX_TRANSACTION_LIMIT = 50000

    df_valid = df_clean[df_clean['Amount'] <= MAX_TRANSACTION_LIMIT]

    return df_valid
