import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://realpython.github.io/fake-jobs/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

job_data = []

for job in jobs:
    title = job.find("h2", class_="title").text.strip()
    company = job.find("h3", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()
    date_posted = job.find("time").text.strip()
    footer = job.find("footer",class_="card-footer")
    links = footer.find_all("a")
    apply_link = links[1]['href'] if len(links) > 1 else "No apply link"
    
    # print(f"Title: {title}\nCompany: {company}\nLocation: {location}\nDate Posted: {date_posted}\nApply Link: {apply_link}\n{'-'*40}\n")
    
    # get job description

    job_page = requests.get(apply_link)
    job_soup = BeautifulSoup(job_page.text, "html.parser")
    description = job_soup.find("div", class_="content").text.strip()

    # print(title)
    # print(description[:100])
    # print(f"{'-'*50}\n")

    job_data.append({
        "title": title,
        "company": company,
        "location": location,
        "date_posted": date_posted,
        "apply_link": apply_link,
        "description": description
    })

    # convert into dataframe

df = pd.DataFrame(job_data)

    #save to csv
df.to_csv("job_data.csv", index=False, encoding="utf-8")
print("Data saved to job_data.csv")

  
  
