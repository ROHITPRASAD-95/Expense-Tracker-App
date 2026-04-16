import pandas as pd

def clean_data(df):
    df['Date'] = pd.to_datetime(df['Date'])
    df['Amount'] = pd.to_numeric(df['Amount'])

    df['Category'] = df['Category'].str.title()
    df['Type'] = df['Type'].str.title()

    df['Month'] = df['Date'].dt.month_name()

    df.to_csv("data/cleaned_expenses.csv", index=False)

    return df