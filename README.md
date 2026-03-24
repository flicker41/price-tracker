# Amazon Price Tracker

A simple Python script to scrape and monitor the price of a specific product on Amazon India using `BeautifulSoup` and `requests`.

## Features
- Scrapes the product title and current price from Amazon.
- Runs continuously, checking the price every hour.
- Alerts you when the price drops below a specified threshold (currently set to ₹45,000 for a specific item).

## Prerequisites
- Python 3.x
- Required Python packages (listed in `requirement.txt`)

## Installation

1. Clone or download this repository.
2. Install the required dependencies using pip:
   ```bash
   pip install -r requirement.txt
   ```
   *(Note: The standard package name for BeautifulSoup is `beautifulsoup4`. If you encounter issues, try running `pip install beautifulsoup4 requests`)*

## Usage

1. Open `price_scraper.py` in a text editor.
2. Modify the `URL` variable to point to the Amazon product page you want to track.
3. Update the target price threshold in the `if` condition within the `check_price()` function:
   ```python
   if current_price < YOUR_TARGET_PRICE:
       print("ALERT: PRICE DROP!")
   ```
4. Run the script:
   ```bash
   python price_scraper.py
   ```

The script will check the price immediately and then wait for 1 hour (3600 seconds) before checking again. Leave the terminal open for it to monitor the price continuously.

## How it works
- It uses the `requests` library to fetch the HTML content of the Amazon page.
- It passes custom headers (User-Agent, Accept-Language, etc.) to simulate a real browser request and avoid being blocked.
- It uses `BeautifulSoup` to parse the HTML and extract the product title and price using their specific HTML IDs and classes (`productTitle`, `corePriceDisplay_desktop_feature_div`, etc.).

## Disclaimer
Web scraping Amazon can be against their Terms of Service. This script is for educational purposes only. Amazon frequently changes their website layout, which might break this scraper. If the script cannot find the price, you will need to inspect the Amazon page and update the HTML element IDs/classes in the script.
