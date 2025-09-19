"""
emet/job_scraper.py

JobScraper - this class for script Job Board
Read all selectors from YAML , collect vacancies and saves them to CSV.
"""

import csv
import time
from selenium.webdriver.common.by import By



class JobScraper:
    def __init__(self, driver, base_url="https://www.emetemployment.ca/job-board/"):
        self.driver = driver
        self.base_url = base_url
        self.jobs = []

    def scrape(self, max_jobs=10):
        print("⏳ Waiting page loading")
        self.driver.get(self.base_url)
        time.sleep(5)  # wait for iframe

        # switch to iframe
        iframe = self.driver.find_element(By.TAG_NAME, "iframe")
        self.driver.switch_to.frame(iframe)
        print("✅ Switched in iframe")

        jobs = []
        links = self.driver.find_elements(By.CSS_SELECTOR, "a[id*='lnkJobDetails']")

        for link in links:
            try:
                title = link.text.strip()
                if not title or title == "❐":
                    continue  # пропускаем пустые и мусорные ссылки

                href = link.get_attribute("href")

                job = {
                    "title": title,
                    "company": "Emet Employment",
                    "location": "Toronto, ON",
                    "date_posted": "",  # пока пусто, добавим при заходе внутрь
                    "link": href,
                }
                jobs.append(job)

                if len(jobs) >= max_jobs:
                    break
            except Exception as e:
                print(f"⚠ Error : {e}")
                continue

        self.jobs = jobs
        print(f"✅ Collected {len(jobs)} vacancy")
        return jobs

    def save_to_csv(self, filename="jobs.csv"):
        if not self.jobs:
            print("⚠ No vacancy for save.")
            return

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["title", "company", "location", "date_posted", "link"])
            writer.writeheader()
            writer.writerows(self.jobs)

        print(f"✅ Saved {len(self.jobs)} vacancy in {filename}")

