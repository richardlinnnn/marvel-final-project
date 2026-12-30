
# Beyond the Heroes: Exploring the Marvel Universe Through Data

**Author:** Richard Lin  
**University:** University of Illinois Urbana-Champaign  
**Project:** IS 445 - Data Visualization

## Project Overview

This project presents an interactive data analytics dashboard designed to explore historical trends, character alignments, and comic book appearances within the Marvel Universe.

Using Python, Pandas, Altair, and Streamlit, the project transforms raw character data into interactive visualizations that allow users to explore patterns, compare character categories, and identify meaningful insights.

## Live Application

[View the Interactive Streamlit Dashboard](https://marvel-final-project-richard.streamlit.app/)

## Dataset

- **Source:** FiveThirtyEight / Marvel Wikia
- **Dataset:** Marvel Comic Characters
- **Total records:** 16,376
- **Total original features:** 13
- **File:** marvel-wikia-data.csv

The dataset includes information about character names, moral alignment, gender, comic book appearances, and introduction years.

[Original Dataset and Documentation](https://github.com/fivethirtyeight/data/tree/master/comic-characters)

## Technologies Used

- Python
- Pandas
- Altair
- Streamlit
- Jupyter Notebook
- Visual Studio Code
- GitHub
- Streamlit Community Cloud

## Methodology

1. Data collection and exploration
2. Data cleaning and preprocessing
3. Exploratory data analysis
4. Statistical analysis and aggregation
5. Interactive data visualization development
6. Dashboard integration using Streamlit
7. Cloud deployment

## Dashboard Features

### Character Introductions Over Time

An interactive line chart displays the number of Marvel characters introduced each year. Users can adjust the year range to explore historical trends.

### Character Alignment Distribution

An interactive bar chart compares different character alignments, allowing users to explore the distribution of heroes, villains, and neutral characters.

### Most Frequently Appearing Characters

A horizontal bar chart identifies characters with the highest number of comic book appearances. Users can customize the number of characters displayed and filter by alignment.

### Character Appearance Distribution

An interactive histogram examines the distribution of comic book appearances, with adjustable appearance limits and histogram bins.

## Key Findings

- Analyzed 16,376 Marvel character records across 13 original dataset features.
- Developed four interactive visualizations with customizable filters.
- Character introductions peaked in 1993, with 554 new characters.
- Villain-aligned characters represented the largest recorded alignment category.
- Spider-Man, Captain America, and Wolverine were among the most frequently appearing characters.
- Eight of the ten most frequently appearing characters were classified as good.
- The median number of comic book appearances was only three, indicating a highly right-skewed distribution.

## Visualizations

### Character Introductions Over Time

![Character Introductions Over Time](character_introductions.png)

An interactive time-series visualization with an adjustable year range, displaying historical character introduction trends from 1939 to 2013.

### Character Alignment Distribution

![Character Alignment Distribution](alignment_distribution.png)

An interactive bar chart comparing good, bad, neutral, and unknown character alignments through multi-select filtering.

### Most Frequently Appearing Characters

![Most Frequently Appearing Characters](top_characters.png)

A dynamic ranking visualization with character alignment filters and an adjustable number of displayed characters.

### Character Appearance Distribution

![Character Appearance Distribution](appearance_distribution.png)

An interactive histogram with customizable bin sizes, illustrating the right-skewed distribution of comic book appearances. The example shown is limited to 100 appearances.

## Limitations and Future Improvements

The dataset represents historical Marvel comic book records and does not reflect recent character introductions or appearances.

Missing values and incomplete character attributes may also affect certain analyses.

Future improvements could include:

- Integrating more recent Marvel character data.
- Incorporating additional comic book and character attributes.
- Expanding interactive filtering capabilities.
- Comparing character trends across different comic book universes.
- Developing predictive models for character popularity.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/richardlinnnn/marvel-final-project.git
   ```

2. Navigate to the project folder:

   ```bash
   cd marvel-final-project
   ```

3. Install the required Python packages:

   ```bash
   pip install -r requirements.txt
   ```

4. If the application requires a local dataset, download `marvel-wikia-data.csv` from the original dataset source and place it in the project folder.

5. Launch the Streamlit application:

   ```bash
   python3 -m streamlit run app.py
   ```

## Conclusion

This project demonstrates how data cleaning, exploratory data analysis, statistical analysis, and interactive visualization can transform raw datasets into accessible analytical insights.

By integrating Python-based data processing with interactive dashboard development and cloud deployment, the project highlights the practical application of data analytics and information visualization techniques.

## Author

Richard Lin

University of Illinois Urbana-Champaign

Information Science | Minor in Business

[GitHub](https://github.com/richardlinnnn)
