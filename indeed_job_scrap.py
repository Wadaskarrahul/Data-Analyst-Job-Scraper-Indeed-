import time
import random
import logging
import pandas as pd

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc


# ================= CONFIG =================
BASE_URL = "https://in.indeed.com/jobs?q=data+analyst&l=India"
MAX_PAGES = 1
DELAY_RANGE = (4, 8)


# ================= LOGGER =================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


# ================= DRIVER =================
def setup_driver():
    options = uc.ChromeOptions()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
    )

    driver = uc.Chrome(
        version_main=147,
        options=options)
    return driver


# ================= UTIL =================
def random_delay(a=2, b=5):
    time.sleep(random.uniform(a, b))


# ================= GET JOB CARDS =================
def get_job_cards(driver):
    wait = WebDriverWait(driver, 15)
    return wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "job_seen_beacon"))
    )


# ================= EXTRACT BASIC DATA =================
def extract_job_data(job):
    try:
        title = job.find_element(By.CSS_SELECTOR, "h2.jobTitle span").text
        job_link = job.find_element(By.CSS_SELECTOR, "h2.jobTitle a").get_attribute("href")
        company = job.find_element(By.CSS_SELECTOR, "[data-testid='company-name']").text
        location = job.find_element(By.CSS_SELECTOR, "[data-testid='text-location']").text

        return {
            "title": title,
            "company": company,
            "location": location,
            "job_link": job_link
        }

    except Exception as e:
        logging.error(f"Error extracting job data: {e}")
        return None


# ================= EXTRACT DESCRIPTION =================
def extract_job_description(driver, job, expected_title):
    try:
        driver.execute_script("arguments[0].scrollIntoView();", job)
        time.sleep(1)

        job.click()

        wait = WebDriverWait(driver, 15)

        # Wait until right panel title matches clicked job
        wait.until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, "h2.jobsearch-JobInfoHeader-title"),
                expected_title
            )
        )

        desc = driver.find_element(By.ID, "jobDescriptionText").text
        return " ".join(desc.split())

    except Exception as e:
        logging.error(f"Error extracting job description: {e}")
        return "No description available"
    

# ================= SCRAPE ONE PAGE =================
def scrape_one_page(driver, page_num):
    logging.info(f"Scraping page {page_num}")
    job_cards = get_job_cards(driver)
    page_data = []

    previous_desc = ""

    for idx in range(len(job_cards)):
        try:
            job_cards = get_job_cards(driver)
            job = job_cards[idx]

            job_data = extract_job_data(job)
            if not job_data:
                continue

            description = extract_job_description(
                        driver,
                        job,
                        job_data["title"]   
                    )

            previous_desc = description   

            job_data["description"] = description
            page_data.append(job_data)

            logging.info(f"Extracted job {idx + 1}")
            random_delay()

        except Exception as e:
            logging.error(f"Error processing job {idx + 1}: {e}")
            continue

    return page_data

# ================= MAIN SCRAPER =================
def scrape_jobs():
    driver = setup_driver()
    all_jobs = []

    try:
        for page in range(0, MAX_PAGES * 10, 10):
            url = f"{BASE_URL}&start={page}"
            driver.get(url)

            random_delay(5, 8)

            page_data = scrape_one_page(driver, page // 10 + 1)
            all_jobs.extend(page_data)

    finally:
        driver.quit()

    return all_jobs


# ================= SAVE CSV =================
def save_to_csv(data):
    df = pd.DataFrame(data)

    df.drop_duplicates(subset=["job_link"], inplace=True)
    df.fillna("N/A", inplace=True)

    df.to_csv("scraped_indeed_jobs.csv", index=False, encoding="utf-8")

    logging.info(f"Saved {len(df)} records to CSV")


# ================= MAIN =================
def main():
    logging.info("Starting job scraping")

    data = scrape_jobs()

    save_to_csv(data)

    logging.info("Job scraping completed")


if __name__ == "__main__":
    main()