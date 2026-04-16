def analyze_data(df):
    expense_df = df[df['Type'] == 'Expense']

    category_sum = expense_df.groupby('Category')['Amount'].sum()
    monthly_sum = expense_df.groupby('Month')['Amount'].sum()

    return category_sum, monthly_sum