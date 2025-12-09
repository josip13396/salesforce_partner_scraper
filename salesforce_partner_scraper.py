import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

"""Demo Selenium scraper for a Salesforce-style partner listing.
You can adapt the selectors and URLs to a real partner directory.
"""

PARTNER_URLS = [
    "https://example.com/partner/1",
    "https://example.com/partner/2",
]

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def scrape_partner(driver, url: str) -> dict:
    driver.get(url)
    wait = WebDriverWait(driver, 15)
    data = {"url": url}

    # Partner name
    try:
        name_el = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "h1")))
        data["partner_name"] = name_el.text.strip()
    except Exception:
        data["partner_name"] = ""

    # HQ location (example CSS selector)
    try:
        hq_el = driver.find_element(By.CSS_SELECTOR, ".hq-location")
        data["hq_location"] = hq_el.text.strip()
    except Exception:
        data["hq_location"] = ""

    # Languages (example CSS selector)
    try:
        lang_el = driver.find_element(By.CSS_SELECTOR, ".languages")
        data["languages"] = lang_el.text.strip()
    except Exception:
        data["languages"] = ""

    return data

def main():
    driver = get_driver()
    rows = []
    try:
        for url in PARTNER_URLS:
            print(f"Scraping: {url}")
            rows.append(scrape_partner(driver, url))
            time.sleep(2)
    finally:
        driver.quit()

    if rows:
        with open("salesforce_partners_demo.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        print("Saved data to salesforce_partners_demo.csv")
    else:
        print("No data scraped.")

if __name__ == "__main__":
    main()
