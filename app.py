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

# Visualization 1: Marvel characters over time
st.header("How Has the Marvel Universe Grown Over Time?")

st.write("""
The Marvel Universe has expanded over several decades,
with new characters being introduced to different
comic book stories. Looking at when these characters
first appeared helps us understand how the Marvel
Universe has developed over time.

Use the slider below to explore different periods
and hover over the chart to see how many characters
were introduced each year.
""")

# Prepare the year data
year_data = df.dropna(subset=["Year"]).copy()
year_data["Year"] = year_data["Year"].astype(int)

min_year = int(year_data["Year"].min())
max_year = int(year_data["Year"].max())

# Interactive year slider
year_range = st.slider(
    "Select a year range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

# Filter the dataset
filtered_years = year_data[
    (year_data["Year"] >= year_range[0]) &
    (year_data["Year"] <= year_range[1])
]

# Count characters introduced each year
year_counts = (
    filtered_years.groupby("Year")
    .size()
    .reset_index(name="Characters")
)

# Create the interactive line chart
year_chart = alt.Chart(year_counts).mark_line(
    point=True,
    color="#C8102E",
    strokeWidth=3
).encode(
    x=alt.X(
        "Year:Q",
        title="Year",
        axis=alt.Axis(format="d"),
        scale=alt.Scale(zero=False)
    ),
    y=alt.Y(
        "Characters:Q",
        title="Number of New Characters"
    ),
    tooltip=[
        alt.Tooltip("Year:Q", format="d"),
        alt.Tooltip("Characters:Q")
    ]
).properties(
    title="Marvel Character Introductions by Year",
    height=450
).interactive()

st.altair_chart(year_chart, use_container_width=True)

st.caption(
    "Source: FiveThirtyEight / Marvel Wikia. "
    "Characters with missing introduction years are excluded."
)

st.metric(
    "Characters Introduced During Selected Period",
    f"{len(filtered_years):,}"
)
st.write("""
One interesting pattern in the data is the increase
in new characters during the early 1990s. In 1993,
554 characters were introduced, making it the
highest point between 1980 and 2000. The number
declined afterward, showing that the growth of
the Marvel Universe was not consistent every year.
This helps us understand how character introductions
changed across different periods.
""")

# Visualization 2: Character alignment
st.header("Heroes, Villains, or Somewhere in Between?")

st.write("""
Now that we have explored how the Marvel Universe
has grown over time, let's take a closer look at
the different roles these characters play.

Not every Marvel character is a superhero. Some
are villains, while others do not clearly fit into
either category. Comparing these groups helps us
understand the variety of characters in Marvel
comic books.
""")

# Prepare character alignment data
alignment_data = df.copy()

alignment_data["ALIGN"] = (
    alignment_data["ALIGN"].fillna("Unknown")
)

# Interactive category filter
alignment_options = sorted(
    alignment_data["ALIGN"].unique().tolist()
)

selected_alignments = st.multiselect(
    "Select character alignments",
    options=alignment_options,
    default=alignment_options
)

# Filter selected categories
filtered_alignment = alignment_data[
    alignment_data["ALIGN"].isin(selected_alignments)
]

# Count characters in each category
alignment_counts = (
    filtered_alignment.groupby("ALIGN")
    .size()
    .reset_index(name="Characters")
)

# Create interactive bar chart
alignment_chart = alt.Chart(
    alignment_counts
).mark_bar(
    cornerRadiusEnd=5
).encode(
    x=alt.X(
        "ALIGN:N",
        title="Character Alignment",
        sort="-y",
        axis=alt.Axis(labelAngle=0)
    ),
    y=alt.Y(
        "Characters:Q",
        title="Number of Characters"
    ),
    color=alt.Color(
        "ALIGN:N",
        scale=alt.Scale(
            domain=[
                "Good Characters",
                "Bad Characters",
                "Neutral Characters",
                "Unknown"
            ],
            range=[
                "#2563EB",
                "#C8102E",
                "#E5A000",
                "#9CA3AF"
            ]
        ),
        legend=None
    ),
    tooltip=[
        alt.Tooltip(
            "ALIGN:N",
            title="Character Alignment"
        ),
        alt.Tooltip(
            "Characters:Q",
            title="Number of Characters",
            format=","
        )
    ]
).properties(
    title="Distribution of Marvel Character Alignments",
    height=400
)

st.altair_chart(
    alignment_chart,
    use_container_width=True
)

st.caption(
    "Source: FiveThirtyEight / Marvel Wikia. "
    "Characters without a recorded alignment "
    "are classified as Unknown."
)
# Data source
st.header("Data Source")

st.markdown("""
[FiveThirtyEight - Marvel Comic Characters Dataset](https://github.com/fivethirtyeight/data/tree/master/comic-characters)
""")

