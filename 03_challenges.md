# Challenges and How I Solved Them

1. **Garbled text.** The first scrape showed characters such as "âa" where dashes should be. The page was being read with the wrong encoding. Setting the encoding to UTF-8 fixed it.

2. **Useless rows.** The first scrape collected many short headings and labels with no value. I added a minimum length filter and removed duplicates.

3. **Limited leadership information.** The About page names five people in one sentence, with no dates. It does not list a CFO, CTO, COO, or headquarters. These are recorded as NOT FOUND ON OFFICIAL PAGE instead of being guessed.

4. **Conflicting third-party sources.** Searches for the CFO, CTO and COO returned different names on different sites. For example, one site names Jai Anand as CFO, another names Christopher van Cott. One site names a person as CTO who appears to be an error, because the name matches a football player. A search also returned a 2000 press release about a different company called Zoho Corporation in California. None of these names were used in the leadership records. They are listed in missing_roles.csv as unverified.

5. **Outdated statement.** One paragraph still calls Sridhar Vembu the CEO, while another says he moved to Chief Scientist. The newer statement was used and the older one was excluded.

6. **Timeline is not a current list.** The About page lists office and campus openings by year. It does not say which are still open. Each entry is recorded with its year, and the dashboard says so.

7. **Headquarters.** The page mentions a Chennai campus in 2015 but does not state a headquarters. The field is marked NOT STATED rather than guessed.

8. **Automated tagging limits.** The keyword rules sometimes tag a row with the wrong topic. The topics are a quick overview, not a verified classification.

9. **LinkedIn.** LinkedIn blocks automated access and prohibits scraping. Profile links were left blank rather than collected automatically.

[ADD: any problem you hit while running the code, how you found the cause, and how you fixed it.]
