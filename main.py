# main.py
from scraper.scraper import scrape_data
from utils.clean_data import clean_data
from visualizer.graphs import plot_graphs
from summarizer.insight import generate_summary

import streamlit as st

st.title("🔍 Data Scraper & Visualizer")

keyword = st.text_input("Enter keyword to analyze:")

if keyword:
    with st.spinner("Scraping data..."):
        raw_data = scrape_data(keyword)

    if raw_data:
        df = clean_data(raw_data)
        st.success("Data scraped and cleaned!")

        st.subheader("📊 Visualizations")
        plot_graphs(df)

        st.subheader("🧠 AI Summary")
        summary = generate_summary(df)
        st.write(summary)
    else:
        st.error("No data found for this keyword.")
