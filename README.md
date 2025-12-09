# Salesforce-style Partner Scraper (Demo)

This is a Selenium demo project that shows how to scrape a partner directory
similar to Salesforce AppExchange or other consulting listings.

## What it does

- Opens each partner detail page from `PARTNER_URLS`
- Extracts:
  - Partner name
  - HQ location
  - Languages
  - URL
- Saves everything into `salesforce_partners_demo.csv`

## How to use

1. Install Selenium and a browser driver:

   ```bash
   pip install selenium
   ```

2. Replace the dummy `PARTNER_URLS` list with real URLs.
3. Adjust the CSS selectors (`.hq-location`, `.languages`, etc.) to match the actual HTML structure.
4. Run:

   ```bash
   python salesforce_partner_scraper.py
   ```

This project is meant as a **portfolio demo** for web scraping and Selenium automation.
