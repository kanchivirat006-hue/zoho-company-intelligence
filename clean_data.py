import re
import pandas as pd

df = pd.read_csv("company_data.csv", encoding="utf-8-sig")

# Step 1: remove empty, duplicate and very short rows
df = df.dropna(subset=["Information"])
df["Information"] = df["Information"].str.strip()
df = df.drop_duplicates(subset=["Information"])
df = df[df["Information"].str.split().str.len() >= 4]

# Step 2: tag each row with a topic using simple keyword rules
RULES = [
    ("Leadership", r"\bceo\b|chief|co-founder|founder|vembu|davey|ganesan|tony thomas"),
    ("Recognition", r"award|recogni[sz]|winner|named|ranked|honou?rs|receives|finalist|best"),
    ("Milestone", r"million|years|decade|anniversary|turns|celebrat"),
    ("Partnership", r"partner|alliance|distributor"),
    ("Product Launch", r"launch|introduc|announc|unveil|say hello|release|presenting"),
]


def get_topic(text):
    lowered = text.lower()
    for topic, pattern in RULES:
        if re.search(pattern, lowered):
            return topic
    return "Other"


df["Topic"] = df["Information"].apply(get_topic)

# Step 3: save the cleaned file
df.to_csv("clean_company_data.csv", index=False, encoding="utf-8-sig")

print("Cleaned rows:", len(df))
print(df["Topic"].value_counts())
