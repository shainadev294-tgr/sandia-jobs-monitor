from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import re

url = "https://www.sandia.gov/careers/careers/students-and-postdocs/internships-co-ops/"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(url, wait_until="domcontentloaded")

    # Wait briefly for the JavaScript job widget inside #nm-jobs to populate
    page.wait_for_selector("#ca-jobs a", state="attached", timeout=15000)
    page.wait_for_timeout(1500)
    html = page.content()
    browser.close()

soup = BeautifulSoup(html, "html.parser")
jobs = soup.find("ul", id="ca-jobs").find_all("a", href=True)

for job in jobs:
    if re.search(r"High School", job.get_text(strip=True), re.IGNORECASE):
        print(job["href"])