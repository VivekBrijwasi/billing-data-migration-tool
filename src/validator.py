def validate_data(df):

    valid = []
    invalid = []

    for _, row in df.iterrows():

        if row['amount'] > 0 and '@' in row['email']:
            valid.append(row)
        else:
            invalid.append(row)

    return valid, invalid