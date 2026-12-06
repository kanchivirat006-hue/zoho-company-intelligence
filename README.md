# Zoho Corporation: Company Intelligence Dashboard

This project collects public information from Zoho's About page, cleans it, and presents it in an interactive dashboard.

## Files
- company_scraper.py: downloads the About page and saves its text to company_data.csv
- clean_data.py: removes duplicates and tags each row by topic
- people.csv: leadership records taken from the About page, with a Verified column
- network.csv: partners, divisions and alliances named on the About page
- locations.csv: office and campus openings from the dated About page timeline
- missing_roles.csv: roles the official page does not list
- app.py: Streamlit dashboard
- docs/: scraping explanation, AI tools used, and challenges

## Verification
Each leadership record in people.csv has a Verified column. A record is marked "Yes" only after its wording has been found on the source page.

## Run locally
pip install -r requirements.txt
python company_scraper.py
python clean_data.py
streamlit run app.py

Live site: [add your Streamlit URL]
GitHub repository: [add your GitHub URL]
