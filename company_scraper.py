import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://www.zoho.com/aboutus.html"

# Download the page. Stop with an error if the page does not load.
response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)
response.raise_for_status()
response.encoding = "utf-8"  # fixes garbled characters such as "âa"

soup = BeautifulSoup(response.text, "html.parser")
rows = []

if soup.title:
    rows.append({
        "Category": "Website Title",
        "Information": soup.title.get_text(strip=True),
        "Source": URL,
    })

# Collect headings and paragraphs
for tag in soup.find_all(["h1", "h2", "p"]):
    text = tag.get_text(" ", strip=True)
    if len(text) < 25:  # skip short labels
        continue
    category = "Heading" if tag.name in ("h1", "h2") else "Paragraph"
    rows.append({"Category": category, "Information": text, "Source": URL})

df = pd.DataFrame(rows).drop_duplicates(subset=["Category", "Information"])
df.to_csv("company_data.csv", index=False, encoding="utf-8-sig")

print("Saved", len(df), "rows to company_data.csv")
