# Nintendo Game Ratings — Data Visualization Portfolio

A Streamlit portfolio and interactive mini analytics project exploring historical Nintendo-related game records, platform representation and critic and user ratings. Created for DSML 2120 Project 2 at Metropolitan State University of Denver.

## Author
Normis — Data Science and Machine Learning student. Replace the display name with your preferred professional name before publishing if desired.

## App navigation
- **Professional Bio:** academic interests, skills and visualization philosophy.
- **EDA Gallery:** five interactive Plotly charts with questions, reading guides, observations and sources.
- **Dashboard:** platform and release-year controls, three reactive KPIs, two linked visuals and filtered data.
- **Future Work:** improvements and reflection on the Lab 4.3 dashboard design.
- Previous portfolio labs remain available on their original pages.

## Dataset
[Nintendo Game Ratings CSV](https://github.com/parkernisbet/nintendo-game-ratings/blob/main/nintendo_ratings.csv)

The file contains 1,026 data records and 9 original columns. Complete release dates range from 1996 to 2021. The original platform labels are retained, including iOS and unusual labels. No exact duplicate rows were found. Release dates are parsed into a year column; 31 incomplete dates are excluded from year-based charts and the dashboard. Missing scores are retained as missing; charts and averages that require ratings omit only the relevant missing values. There are 640 records with both ratings. No missing scores are filled with zero.

## Limitations and accessibility
The data covers a historical selection of games, not all releases, sales, or individual reviews. Missing values and the selection of titles may affect comparisons. Critic scores use a 0–100 scale and user scores use a 0–10 scale. Charts use descriptive titles, units, hover details, written observations and a color-vision-friendly palette.

## Requirements and running locally
From the existing `streamlit_DSML` folder, install the packages in `requirements.txt` and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The new pages belong in `pages/`, and `nintendo_ratings.csv` belongs in `data/`. Keep the original `app.py` and previous lab files.

## AI assistance acknowledgment
I used ChatGPT to brainstorm questions and assist with adapting the class Streamlit examples, checking calculations and drafting code and documentation; I reviewed the resulting analysis and code for the project.
