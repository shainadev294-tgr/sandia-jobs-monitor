from bs4 import BeautifulSoup
import requests
from playwright.sync_api import sync_playwright
import re
import os
import json

url = "https://www.sandia.gov/careers/careers/students-and-postdocs/internships-co-ops/"
webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")
seen_jobs_file = "seen_jobs.json"

def send_alert(title, link):
    payload = {
        "content": "New job posting: " + str(title)+ "\n" + str(link)
    }
    response = requests.post(webhook_url, json=payload, timeout=15)

def load_seen_jobs_file():
    if os.path.exists(seen_jobs_file):
        with open(seen_jobs_file, "r", encoding="utf-8") as f:
            return set(json.load(f))
    return set()

def save_seen_jobs_file(seen_jobs):
    with open(seen_jobs_file, "w", encoding="utf-8") as f:
        json.dump(sorted(list(seen_jobs)), f, indent=2)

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

seen_jobs = load_seen_jobs_file()
updated_seen_jobs_file = False


for job in jobs:
    title = job.get_text(" ", strip=True)
    link = job["href"]
    if re.search(r"High School", title, re.IGNORECASE) and title not in seen_jobs:
        send_alert(title, link)
        seen_jobs.add(title)
        updated_seen_jobs_file = True

if updated_seen_jobs_file:
    save_seen_jobs_file(seen_jobs)