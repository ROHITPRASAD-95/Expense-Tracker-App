import pandas as pd
import numpy as np

def create_data():
    np.random.seed(42)

    dates = pd.date_range(start="2024-01-01", periods=200)
    categories = ['Food', 'Rent', 'Travel', 'Shopping', 'Bills', 'Entertainment']
    types = ['Expense', 'Income']

    data = {
        "Date": np.random.choice(dates, 200),
        "Category": np.random.choice(categories, 200),
        "Amount": np.random.randint(100, 5000, 200),
        "Type": np.random.choice(types, 200, p=[0.8, 0.2])
    }

    df = pd.DataFrame(data)
    df.to_csv("data/expenses.csv", index=False)

    return df