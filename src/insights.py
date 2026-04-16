def generate_insights(category_sum):
    print("\n📊 Insights:")
    print("Highest Spending Category:", category_sum.idxmax())
    print("Lowest Spending Category:", category_sum.idxmin())
    print("Total Spending:", category_sum.sum())