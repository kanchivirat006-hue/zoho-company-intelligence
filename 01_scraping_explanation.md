# Scraping and Automation Process

The script company_scraper.py collects the public About page at https://www.zoho.com/aboutus.html.

1. It sends one request to the page and stops with an error if the page does not load.
2. It reads the HTML with BeautifulSoup and collects the page title, all h1 and h2 headings, and all paragraphs.
3. It skips very short text and removes duplicate rows.
4. It saves the result to company_data.csv with three columns: Category, Information, and Source.

clean_data.py removes empty, duplicate and very short rows. It then tags each row with a topic: Leadership, Recognition, Milestone, Partnership, Product Launch, or Other. The tags come from simple keyword rules.

The script reads one public page each time it runs. It does not log in, bypass restrictions, or scrape LinkedIn.

Three files were compiled by reading the About page text rather than by the scraper: people.csv (leadership), network.csv (partners and divisions), and locations.csv (office and campus openings from the dated timeline). Each row lists the page it came from. The leadership records were confirmed by finding their wording on the page.

[ADD: the date you last ran the scraper and the number of rows it saved.]
