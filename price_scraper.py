import requests
from bs4 import BeautifulSoup
import time

URL = "https://www.amazon.in/dp/B0GL8H6Q22/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://www.google.com/"
}

def check_price():
    try:
        page = requests.get(URL, headers=headers, timeout=10)
        soup = BeautifulSoup(page.content, 'html.parser')
        
        title = soup.find(id="productTitle")
        price_container = soup.find("div", {"id": "corePriceDisplay_desktop_feature_div"})
        
        if title and price_container:
            price = price_container.find("span", {"class": "a-price-whole"})
            if price:
                title = title.get_text().strip()
                price_raw = price.get_text().strip().replace(',', '').replace('.', '')
                current_price = int(price_raw)
                
                print(f"[{time.strftime('%H:%M:%S')}] {title[:70]}...")
                print(f"Price: Rs. {current_price}")

                if current_price < 45000:
                    print("ALERT: PRICE DROP!")
        else:
            print("Data not found. Check URL or Layout.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    while True:
        check_price()
        time.sleep(3600)