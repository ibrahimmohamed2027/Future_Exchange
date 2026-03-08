from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
from datetime import datetime

def fetch_egx_data():
    chrome_options = Options()
    
    # إعدادات إجبارية للعمل كـ Root وفي بيئة Termux
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox') # أساسي للـ Root
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-setuid-sandbox')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--disable-extensions')
    
    # محاكاة متصفح حقيقي
    user_agent = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    chrome_options.add_argument(f'user-agent={user_agent}')

    # مسار الكروم درايفر
    service = Service(executable_path='/usr/bin/chromedriver')
    
    driver = None
    try:
        print("🚀 Launching Optimized Chromium (Root Mode)...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        url = "https://www.egx.com.eg/ar/MarketSummary.aspx"
        driver.get(url)

        print("⏳ Waiting for EGX Security (15s)...")
        time.sleep(15) 

        html_content = driver.page_source
        tables = pd.read_html(html_content)
        
        if tables:
            print("✅ Data Collected!")
            df = tables[0]
            df['Fetch_Time'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            return df
        return None

    except Exception as e:
        print(f"❌ Scraper Error: {e}")
        return None
    finally:
        if driver:
            driver.quit()

