# Data Analyst Job Scraper (Indeed)
## Project Overview

This project is an automated web scraping pipeline built using Python and Selenium to extract Data Analyst job listings from Indeed.

The scraper collects structured job data such as:

Job Title
Company Name
Location
Job Link
Job Description

The final dataset is cleaned and stored in a CSV file for further analysis.

## Purpose of the Project

The main goal of this project is to:

Automate job collection data instead of manual searching
Analyze hiring trends for Data Analyst roles
Build a real-world data pipeline using web scraping
Prepare datasets for further analysis (Excel, SQL, Power BI)

## What We Achieve

* Automated data collection
* Structured dataset creation
* Real-world scraping experience
* Understanding of dynamic web applications (AJAX loading)
* Handling anti-bot mechanisms (basic level)

## Tech Stack
* Python
* Selenium
* undetected_chromedriver
* Pandas
* Logging
* CSV Storage

## Key Features
* Dynamic content scraping using Selenium
* Handles AJAX-based job description panel
* Uses explicit waits for stable extraction
* Random delays to mimic human behavior
* Deduplication and data cleaning
* Modular and scalable code structure

## Output
The scraper generates:

`scraped_indeed_jobs.csv`

Sample columns:

`title | company | location | job_link | description`

## Challenges Faced

-  Dynamic Content Loading
Job descriptions load in a single reusable panel
Fixed by waiting for title change instead of element presence
-  Bot Detection (Cloudflare)
    - Indeed blocks frequent automated requests
    - Mitigated using:
    - Random delays
    - Custom user-agent
    - undetected_chromedriver
- Duplicate Descriptions Bug
    - Same description repeated for all jobs
    - Fixed by ensuring panel content updates before extraction