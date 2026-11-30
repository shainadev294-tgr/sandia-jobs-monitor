# Sandia Livermore High School Internship Monitor

An automated web scraper that checks the [Sandia National Laboratories Internships & Co-ops](https://www.sandia.gov/careers/careers/students-and-postdocs/internships-co-ops/) page every hour for new Livermore, CA high school postings and sends real-time alerts to Discord.

## How It Works
1. **Dynamic Scraping:** Uses **Playwright** (headless Chromium) and **BeautifulSoup** to render the JavaScript-populated California job feed (`#ca-jobs`) and filter for `"High School"` roles.
2. **State Persistence:** Compares found job URLs against `seen_jobs.json` to prevent duplicate alerts, automatically committing updates back to the repository.
3. **Cloud Automation:** Runs every hour via **GitHub Actions** (`cron: "15 * * * *"`) and sends notifications through a **Discord Webhook** stored in GitHub Secrets.

## Tech Stack
* **Language:** Python 3.11
* **Libraries:** `playwright`, `beautifulsoup4`, `requests`
* **Automation & Alerts:** GitHub Actions, Discord Webhooks

## Setup
1. Clone the repository and install dependencies:
   ```bash
   pip install requests beautifulsoup4 playwright
   playwright install chromium
   ```
2. Add a repository secret named `DISCORD_WEBHOOK_URL` under **Settings > Secrets and variables > Actions**.
3. Enable workflows in the **Actions** tab (runs hourly at `:15` past the hour, or manually via `workflow_dispatch`).
