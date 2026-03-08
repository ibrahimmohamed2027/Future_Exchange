import scraper
import analyzer
import os

def start_app():
    print("Starting 'Future of Exchange' Project...")
    
    # Create data directory if not exists
    if not os.path.exists('data'):
        os.makedirs('data')

    # Step 1: Scrape
    print("Step 1: Fetching live data from EGX...")
    df_data = scraper.fetch_egx_data()
    
    if df_data is not None:
        scraper_path = 'data/raw_egx.csv'
        df_data.to_csv(scraper_path, index=False)
        
        # Step 2: Analyze
        print("Step 2: Analyzing data...")
        analyzer.analyze_my_stocks(scraper_path)
    else:
        print("Failed to get data. Please check your internet connection.")

if __name__ == "__main__":
    start_app()
