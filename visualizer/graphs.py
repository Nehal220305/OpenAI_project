# visualizer/graphs.py

import plotly.express as px
import streamlit as st

def plot_graphs(df):
    df['source'] = df['title'].apply(lambda x: x.split(' ')[0])  # Dummy logic
    source_counts = df['source'].value_counts().reset_index()
    source_counts.columns = ['source', 'count']

    fig = px.bar(source_counts, x='source', y='count', title='Article Source Frequency')
    st.plotly_chart(fig)
