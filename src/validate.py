def validate_data(df):
    rejected = df[
        df['Amount'].isnull() |
        (df['Amount'] < 0) |
        (df['Amount'] > 50000)
    ]

    valid = df[
        ~(df['Amount'].isnull() |
        (df['Amount'] < 0) |
        (df['Amount'] > 50000))
    ]

    return valid, rejected
