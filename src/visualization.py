import matplotlib.pyplot as plt
import seaborn as sns

def create_visuals(category_sum, monthly_sum):

    # Bar Chart
    plt.figure(figsize=(8,5))
    sns.barplot(x=category_sum.index, y=category_sum.values)
    plt.title("Category-wise Spending")
    plt.xticks(rotation=45)
    plt.savefig("outputs/category_spending.png")
    plt.close()

    # Pie Chart
    plt.figure(figsize=(6,6))
    plt.pie(category_sum, labels=category_sum.index, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.savefig("outputs/pie_chart.png")
    plt.close()

    # Line Chart
    monthly_sum.plot(marker='o')
    plt.title("Monthly Trend")
    plt.savefig("outputs/monthly_trend.png")
    plt.close()