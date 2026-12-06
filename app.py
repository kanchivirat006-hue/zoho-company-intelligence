import os

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Zoho Company Intelligence", layout="wide")

if not os.path.exists("clean_company_data.csv"):
    st.error("clean_company_data.csv not found. Run: python clean_data.py")
    st.stop()


@st.cache_data
def load_data():
    people = pd.read_csv("people.csv").fillna("")
    network = pd.read_csv("network.csv").fillna("")
    content = pd.read_csv("clean_company_data.csv").fillna("")
    missing = pd.read_csv("missing_roles.csv").fillna("")
    locations = pd.read_csv("locations.csv").fillna("")
    return people, network, content, missing, locations


people, network, content, missing, locations = load_data()

st.title("Zoho Corporation: Company Intelligence Dashboard")
st.caption(
    "Source: public About page at zoho.com/aboutus.html. Data was collected with a "
    "Python script or compiled from the page text. Each leadership record shows its verification status."
)

overview, leadership, network_tab, locations_tab, charts = st.tabs(
    ["Overview", "Leadership", "Network", "Locations", "Data Visualizations"]
)

with overview:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Leaders recorded", len(people))
    c2.metric("Partners and divisions", len(network))
    c3.metric("Locations listed", len(locations))
    c4.metric("Roles not found", len(missing))

    st.subheader("Company summary")
    st.write(
        "According to its About page, Zoho builds its products in-house rather than through "
        "acquisitions, has never taken outside investment, shows no ads inside its products, and "
        "spends more on customer support and product development than on sales and marketing. "
        "The page also reports more than 100 million users."
    )

    st.subheader("Explore the About page content")
    topic = st.selectbox("Filter by topic", ["All"] + sorted(content["Topic"].unique()))
    search = st.text_input("Search the text")

    view = content.copy()
    if topic != "All":
        view = view[view["Topic"] == topic]
    if search:
        view = view[view["Information"].str.contains(search, case=False, regex=False)]

    st.write(f"Showing {len(view)} rows")
    st.dataframe(view[["Topic", "Information"]], hide_index=True)

with leadership:
    query = st.text_input("Search leaders by name, role or organization")

    shown = people
    if query:
        mask = people.astype(str).apply(
            lambda col: col.str.contains(query, case=False, regex=False)
        ).any(axis=1)
        shown = people[mask]

    for _, person in shown.iterrows():
        with st.container(border=True):
            st.markdown(f"### {person['Name']}")
            st.write(f"**Designation:** {person['Designation']}")
            st.write(f"**Organization:** {person['Organization']}")
            st.write(f"**Category:** {person['Category']}")
            if person["Notes"]:
                st.caption(person["Notes"])
            if person["Profile_URL"]:
                st.markdown(f"[Public profile]({person['Profile_URL']})")
            st.caption(f"Verification: {person['Verified']}")
            st.caption(f"Source: {person['Source_URL']}")

    st.warning("Not found on the official About page: " + ", ".join(missing["Role"]))

with network_tab:
    st.subheader("Partners, divisions and alliances")
    st.dataframe(network, hide_index=True)
    st.caption("Relationships are listed as the About page describes them.")

with locations_tab:
    st.subheader("Office and campus openings, by year")
    st.dataframe(locations, hide_index=True)
    st.caption(
        "Taken from the dated timeline on the About page. The timeline records openings, "
        "so this list does not show which offices are still open today."
    )

with charts:
    st.subheader("Content by topic")
    topic_counts = content["Topic"].value_counts().rename_axis("Topic").reset_index(name="Count")
    st.plotly_chart(px.bar(topic_counts, x="Topic", y="Count"))

    st.subheader("Leadership by category")
    category_counts = people["Category"].value_counts().rename_axis("Category").reset_index(name="Count")
    st.plotly_chart(px.bar(category_counts, x="Category", y="Count"))

    st.subheader("Network by type")
    type_counts = network["Type"].value_counts().rename_axis("Type").reset_index(name="Count")
    st.plotly_chart(px.pie(type_counts, names="Type", values="Count"))

    st.subheader("Location openings by country")
    country_counts = locations["Country"].value_counts().rename_axis("Country").reset_index(name="Count")
    st.plotly_chart(px.bar(country_counts, x="Country", y="Count"))

    st.subheader("Location openings by year")
    year_counts = locations["Year"].value_counts().sort_index().rename_axis("Year").reset_index(name="Count")
    st.plotly_chart(px.bar(year_counts, x="Year", y="Count"))
