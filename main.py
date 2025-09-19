
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from emet.job_scraper import JobScraper


def main():
    # Start browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    # Creat object
    scraper = JobScraper(driver, base_url="https://www.emetemployment.ca/job-board/")

    # Collect 10 first vacancys
    scraper.scrape(max_jobs=10)

    # Safe results
    scraper.save_to_csv("jobs.csv")

    driver.quit()


if __name__ == "__main__":
    main()
