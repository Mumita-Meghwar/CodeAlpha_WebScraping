Task 1 — Web Scraping Books Data
# Overview

This task is part of the CodeAlpha Data Analytics Internship.
The goal is to scrape book details from Books to Scrape and save them in both CSV and Excel formats for further analysis.
# Technologies Used

    Python 3

    Requests — for fetching webpage content

    BeautifulSoup4 — for parsing HTML

    Pandas — for storing and saving data

    OpenPyXL — for Excel file output

# Data Extracted

For each book on the first page:

    Title

    Price

    Availability status

# How It Works

   1 The script sends an HTTP request to the website.

   2 HTML content is parsed using BeautifulSoup.

   3 Relevant book details are extracted and stored in a Pandas DataFrame.

   4 The data is saved as:

    * books.csv

    * books.xlsx
# How to Run

# Install required libraries:

pip install requests beautifulsoup4 pandas openpyxl

# Run the script:

    python webScrap_task1.py

    Output files will be generated in the same folder.

# Sample Output (CSV Preview)
# Title	                 Price	               Availability
A Light in the Attic	£51.77	               In stock
Tipping the Velvet	    £53.74	               In stock
Soumission              £50.10	               In stock