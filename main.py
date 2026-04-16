from src.data_creation import create_data
from src.data_cleaning import clean_data
from src.analysis import analyze_data
from src.visualization import create_visuals
from src.insights import generate_insights

def main():
    print("🚀 Running Expense Tracker App")

    df = create_data()
    df = clean_data(df)

    category_sum, monthly_sum = analyze_data(df)

    create_visuals(category_sum, monthly_sum)
    generate_insights(category_sum)

    print("✅ Project executed successfully")

if __name__ == "__main__":
    main()