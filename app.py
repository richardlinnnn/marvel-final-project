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

# Findings from visualization 2
st.write("""
Interestingly, characters classified as bad make up
the largest group in the dataset, followed by good
characters. There are also many neutral characters
and characters whose alignment is unknown. This
shows that the Marvel Universe is not simply divided
into heroes and villains. However, having more villains
in the dataset does not necessarily mean they appear
more frequently in comic books.
""")

# Visualization 3: Comic book appearances
st.header("Which Marvel Characters Appear the Most?")

st.write("""
While the Marvel Universe contains thousands of
characters, some appear much more frequently than
others. Familiar characters such as Spider-Man,
Captain America, and Wolverine have appeared in
many different comic book stories.

The following visualization allows readers to
explore which characters have the most recorded
comic book appearances. Use the slider to change
the number of characters displayed and the dropdown
menu to explore different character alignments.
""")

# Prepare appearance data
appearance_data = df.dropna(
    subset=["APPEARANCES"]
).copy()

appearance_data["ALIGN"] = (
    appearance_data["ALIGN"].fillna("Unknown")
)

# Interactive alignment filter
appearance_options = ["All Characters"] + sorted(
    appearance_data["ALIGN"].unique().tolist()
)

appearance_alignment = st.selectbox(
    "Filter characters by alignment",
    appearance_options
)

if appearance_alignment != "All Characters":
    appearance_data = appearance_data[
        appearance_data["ALIGN"] == appearance_alignment
    ]

# Interactive slider
top_n = st.slider(
    "Number of characters to display",
    min_value=5,
    max_value=30,
    value=10,
    step=5
)

# Select characters with the most appearances
top_characters = appearance_data.nlargest(
    top_n, "APPEARANCES"
)

# Create horizontal bar chart
appearance_chart = alt.Chart(
    top_characters
).mark_bar(
    cornerRadiusEnd=4
).encode(
    x=alt.X(
        "APPEARANCES:Q",
        title="Number of Comic Book Appearances"
    ),
    y=alt.Y(
        "name:N",
        title="Marvel Character",
        sort="-x",
        axis=alt.Axis(labelLimit=350)
    ),
    color=alt.Color(
        "ALIGN:N",
        title="Character Alignment",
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
        )
    ),
    tooltip=[
        alt.Tooltip(
            "name:N",
            title="Character"
        ),
        alt.Tooltip(
            "APPEARANCES:Q",
            title="Comic Book Appearances",
            format=","
        ),
        alt.Tooltip(
            "ALIGN:N",
            title="Alignment"
        ),
        alt.Tooltip(
            "Year:Q",
            title="Introduction Year",
            format="d"
        )
    ]
).properties(
    title="Marvel Characters with the Most Appearances",
    height=top_n * 35
)

st.altair_chart(
    appearance_chart,
    use_container_width=True
)

st.caption(
    "Source: FiveThirtyEight / Marvel Wikia. "
    "Characters with missing appearance counts "
    "are excluded. Appearance counts do not "
    "necessarily measure character popularity."
)

# Findings from visualization 3
st.write("""
Spider-Man has the most recorded comic book
appearances in the dataset, followed by Captain
America and Wolverine. Another interesting finding
is that eight of the ten most frequently appearing
characters are classified as good.

Although bad characters make up the largest group
in the dataset, none appear in the overall top ten.
This shows that having more characters in a category
does not necessarily mean that those characters
appear more often in comic books.
""")

# Visualization 4: Distribution of appearances
st.header("Do All Marvel Characters Get Equal Attention?")

st.write("""
After exploring the characters with the most
appearances, we can now look at the rest of
the Marvel Universe. Some characters appear
in thousands of comic books, while others
may only appear a few times.

The histogram below helps us understand how
comic book appearances are distributed across
different characters. Each bar represents a
range of appearance counts, and its height
shows how many characters fall into that range.
""")

# Prepare appearance distribution data
distribution_data = df.dropna(
    subset=["APPEARANCES"]
).copy()

# Interactive appearance limit
max_appearances = st.select_slider(
    "Maximum comic book appearances to display",
    options=[10, 25, 50, 100, 250, 500, 1000, 5000],
    value=100
)

# Filter the dataset
filtered_distribution = distribution_data[
    distribution_data["APPEARANCES"] <= max_appearances
]

# Interactive number of bins
bin_count = st.slider(
    "Number of histogram bins",
    min_value=5,
    max_value=50,
    value=20,
    step=5
)

# Create histogram
distribution_chart = alt.Chart(
    filtered_distribution
).mark_bar(
    color="#C8102E",
    opacity=0.85
).encode(
    x=alt.X(
        "APPEARANCES:Q",
        bin=alt.Bin(maxbins=bin_count),
        title="Number of Comic Book Appearances"
    ),
    y=alt.Y(
        "count():Q",
        title="Number of Characters"
    ),
    tooltip=[
        alt.Tooltip(
            "APPEARANCES:Q",
            bin=alt.Bin(maxbins=bin_count),
            title="Appearance Range"
        ),
        alt.Tooltip(
            "count():Q",
            title="Number of Characters",
            format=","
        )
    ]
).properties(
    title="Distribution of Marvel Comic Book Appearances",
    height=450
)

# Allow Altair to handle the full dataset
alt.data_transformers.disable_max_rows()

st.altair_chart(
    distribution_chart,
    use_container_width=True
)

st.caption(
    "Source: FiveThirtyEight / Marvel Wikia. "
    "Characters with missing appearance counts "
    "are excluded."
)

# Summary statistics
col1, col2 = st.columns(2)

col1.metric(
    "Characters in Selected Range",
    f"{len(filtered_distribution):,}"
)

col2.metric(
    "Median Appearances (All Recorded Characters)",
    f"{distribution_data['APPEARANCES'].median():,.0f}"
)

st.write("""
Use the controls above to explore characters
with different numbers of comic book appearances.
This provides a broader view of the Marvel Universe
and helps us understand the difference between
frequently appearing characters and those who
receive less attention.
""")

# Findings from visualization 4
st.write("""
The histogram shows that most characters have
relatively few comic book appearances. The median
number of appearances is only three, meaning that
half of the characters with recorded appearance
counts have appeared three times or fewer.

This is a major difference compared to characters
such as Spider-Man and Captain America, who have
appeared thousands of times. Although the Marvel
Universe contains thousands of characters, only
a small portion appear frequently throughout its
comic book stories.
""")

# Conclusion
st.divider()

st.header("What Can We Learn from the Marvel Universe?")

st.write("""
Exploring the Marvel Universe through data reveals
patterns that may not be obvious when reading comic
books or watching Marvel movies. The number of new
characters introduced each year has changed over
time, with a noticeable increase during the early
1990s.

The data also shows that bad characters outnumber
good characters, yet good characters make up most
of the ten characters with the highest appearance
counts. This suggests that the number of characters
in a particular group does not necessarily reflect
how frequently they appear in comic books.

Finally, the distribution of appearances shows
a large difference between frequently appearing
characters and lesser-known characters. While
some appear thousands of times, many appear only
a few times. Together, these findings provide a
better understanding of how the Marvel comic book
universe has developed and how different characters
contribute to its stories.
""")

# Dataset limitations
st.header("Understanding the Limitations")

st.write("""
Although this dataset provides useful information,
it is important to recognize its limitations.
The dataset is historical, with recorded character
introduction years ranging from 1939 to 2013.
It does not represent the current Marvel Universe
or include every character introduced since then.

Some characters also have missing information,
including introduction years, alignments, and
appearance counts. Additionally, the number of
comic book appearances does not directly measure
how popular a character is among fans.
""")

# Data sources
st.divider()

st.header("Data Sources and Methodology")

st.write("""
All four visualizations were created using the
Marvel Comic Characters dataset published by
FiveThirtyEight and originally collected from
Marvel Wikia. The dataset contains 16,376 character
records and 13 variables.

Python and Pandas were used to prepare and analyze
the data. Altair was used to create the interactive
visualizations, and Streamlit was used to present
the article to the public.
""")

st.markdown("""
- [Original FiveThirtyEight Dataset and Documentation](https://github.com/fivethirtyeight/data/tree/master/comic-characters)
- [Download the Marvel CSV Dataset](https://raw.githubusercontent.com/fivethirtyeight/data/master/comic-characters/marvel-wikia-data.csv)
- [Marvel Project Source Code](https://github.com/richardlinnnn/marvel-final-project)
""")

st.divider()

st.caption(
    "Created by Richard Lin | "
    "University of Illinois Urbana-Champaign | "
    "IS 445 Data Visualization | Fall 2026"
)

