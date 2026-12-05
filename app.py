import streamlit as st
import pandas as pd
import altair as alt

# Page configuration
st.set_page_config(
    page_title="Exploring the Marvel Universe",
    page_icon="🦸",
    layout="wide"
)

# Title and author
st.title("Beyond the Heroes: Exploring the Marvel Universe Through Data")

st.caption("By Richard Lin | IS 445 Final Project")

# Load the Marvel dataset
url = "https://raw.githubusercontent.com/fivethirtyeight/data/master/comic-characters/marvel-wikia-data.csv"

@st.cache_data
def load_data():
    return pd.read_csv(url)

df = load_data()

# Introduction
st.header("Introduction")

st.write("""
The Marvel Universe is home to thousands of characters,
from famous superheroes to lesser-known villains.
Each character has a unique background and plays a
different role in the Marvel Universe.

Have you ever wondered which Marvel characters appear
most frequently in comic books or how the number of
characters has changed over time? This project explores
these questions through interactive data visualizations,
allowing readers to discover interesting patterns and
learn more about the world of Marvel.
""")

# Dataset overview
st.header("Exploring the Dataset")

col1, col2 = st.columns(2)

col1.metric("Total Characters", f"{len(df):,}")
col2.metric("Dataset Columns", len(df.columns))

st.write("""
This dataset contains information about Marvel comic
book characters, including their names, appearances,
character alignments, and introduction years.
""")

st.dataframe(df.head(10))

# Data source
st.header("Data Source")

st.markdown("""
[FiveThirtyEight - Marvel Comic Characters Dataset](https://github.com/fivethirtyeight/data/tree/master/comic-characters)
""")

