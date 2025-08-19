from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import pandas as pd

EDGE_DRIVER_PATH = "D:\\downloads\\edgedriver_win64\\msedgedriver.exe"
driver = webdriver.Edge(service=Service(EDGE_DRIVER_PATH))
driver.get("https://www.linkedin.com/jobs/search/?keywords=software%20engineer&location=Pune")

input("Login/satisfy all pop-ups in browser, then press Enter here...")

jobs = []
job_cards = driver.find_elements(By.CLASS_NAME, "base-card")

for card in job_cards:
    try:
        title = card.find_element(By.CSS_SELECTOR, "h3.base-search-card__title").text
    except:
        title = None
    try:
        company = card.find_element(By.CSS_SELECTOR, "h4.base-search-card__subtitle").text
    except:
        company = None
    try:
        location = card.find_element(By.CSS_SELECTOR, "span.job-search-card__location").text
    except:
        location = None
    jobs.append({
        "title": title,
        "company": company,
        "location": location
    })

driver.quit()
print(jobs)

df = pd.DataFrame(jobs)
df.drop_duplicates(inplace=True)
df = df[df['title'].notnull()]

df.to_csv("jobs.csv", index=False)
print(df.head())
