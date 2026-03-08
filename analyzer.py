import pandas as pd

# Function to filter and analyze specific stocks
def analyze_my_stocks(csv_path):
    try:
        df = pd.read_csv(csv_path)
        
        # Define the stocks you care about (Example: COMI, FWRY)
        # Note: You might need to match the exact column name from the scraper
        print("--- Stock Market Summary ---")
        print(df.head(10)) # Show top 10 stocks
        
        # Calculation: Find stocks with price change > 2%
        # Change 'Change_%' to the actual column name from EGX table
        # high_movers = df[df['Change_%'] > 2.0]
        # return high_movers
        
    except Exception as e:
        print(f"Analysis Error: {e}")

if __name__ == "__main__":
    analyze_my_stocks('data/raw_egx.csv')
