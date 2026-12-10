import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.title("EDA Gallery")
st.caption("Nintendo Game Ratings | Data Visualization Portfolio")

# Cached data loading follows Lab 4.3; the path points to this app's data folder.
@st.cache_data
def load_data():
    df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "nintendo_ratings.csv")
    df["year"] = pd.to_datetime(df["date"], format="%b %d, %Y", errors="coerce").dt.year
    return df

df = load_data()
source = "https://github.com/parkernisbet/nintendo-game-ratings/blob/main/nintendo_ratings.csv"
st.write("Explore the games, platforms, release dates and ratings in this historical dataset. Missing values are kept unless the specific chart requires a score or a valid date.")
st.caption(f"Dataset: {len(df):,} records | [Source]({source})")

# Chart 1: pie chart (platform representation)
st.header("1. Games by platform")
st.write("Question: Which platforms have the most games represented in the dataset?")
platform_counts = df["platform"].value_counts().reset_index()
platform_counts.columns = ["platform", "count"]
fig = px.pie(platform_counts, names="platform", values="count", title="Share of dataset records by platform", color_discrete_sequence=px.colors.qualitative.Safe)
fig.update_traces(textinfo="label+percent", textposition="outside")
st.plotly_chart(fig, use_container_width=True)
st.markdown("""
**How to read this chart**
- Each slice represents a platform label from the dataset.
- The size of a slice represents its share of game records.
- Hover over a slice to see its count and percentage.

**Observations**
- The 3DS is the largest group with 259 records.
- DS and Wii follow with 195 and 188 records, respectively.
- The dataset includes iOS and two unusual platform labels; it is not a complete catalog of Nintendo console releases.
""")
st.caption(f"[Data source]({source})")

# Chart 2: line chart (release dates, not collection dates)
st.header("2. Game records by release year")
st.write("Question: How does the number of game records vary across release years?")
yearly = df.dropna(subset=["year"]).groupby("year", as_index=False).size()
fig = px.line(yearly, x="year", y="size", markers=True, title="Game records by listed release year", labels={"year":"Release year", "size":"Game records"}, color_discrete_sequence=["#0072B2"])
fig.update_yaxes(rangemode="tozero")
st.plotly_chart(fig, use_container_width=True)
st.markdown("""
**How to read this chart**
- The x-axis represents the listed release year.
- The y-axis counts records for that year.
- Peaks represent years with more records in this dataset.

**Observations**
- The highest count is 90 records in 2009.
- The year 2007 has 86 records, another noticeable peak.
- 31 records without a complete release date are excluded; the chart does not show when reviews were collected.
""")
st.caption(f"[Data source]({source})")

# Chart 3: bar chart (missing ratings)
st.header("3. Missing ratings")
st.write("Question: How many records are missing critic or user ratings?")
missing = pd.DataFrame({"Rating type":["Critic score", "User score"], "Missing records":[df["meta_score"].isna().sum(), df["user_score"].isna().sum()]})
fig = px.bar(missing, x="Rating type", y="Missing records", text="Missing records", title="Missing critic and user scores", color_discrete_sequence=["#0072B2"])
st.plotly_chart(fig, use_container_width=True)
st.markdown("""
**How to read this chart**
- Each bar represents one type of rating.
- The height and number show how many records are missing that rating.
- Taller bars indicate more missing information.

**Observations**
- 365 records are missing critic scores.
- 249 records are missing user scores.
- Only 640 records contain both scores; missing values are not evidence of bad games, and the dataset does not explain why all ratings are missing.
""")
st.caption(f"[Data source]({source})")

# Chart 4: histogram (distribution of ratings)
st.header("4. Distribution of user ratings")
st.write("Question: Are high and low user scores equally represented?")
fig = px.histogram(df.dropna(subset=["user_score"]), x="user_score", nbins=20, title="Distribution of available user scores", labels={"user_score":"User score (0–10)"}, color_discrete_sequence=["#0072B2"])
fig.update_yaxes(title="Game records")
fig.update_xaxes(range=[0,10])
st.plotly_chart(fig, use_container_width=True)
st.markdown("""
**How to read this chart**
- The x-axis shows ranges of user scores out of 10.
- The y-axis counts records within each range.
- Taller bars show more games with scores in that range.

**Observations**
- 777 records have a user rating, with a median of 7.9.
- 364 have scores of 8 or higher, while 17 have scores below 5.
- Higher scores are common among the available ratings, but the dataset contains aggregate scores rather than individual positive or negative reviews.
""")
st.caption(f"[Data source]({source})")

# Chart 5: scatter plot (relationship between critic and user scores)
st.header("5. Critic scores compared with user scores")
st.write("Question: Do games with high critic scores tend to have high user scores?")
rated = df.dropna(subset=["meta_score", "user_score"])
fig = px.scatter(rated, x="meta_score", y="user_score", hover_name="title", hover_data=["platform"], title="Critic and user ratings for games with both scores", labels={"meta_score":"Critic score (0–100)", "user_score":"User score (0–10)"}, color_discrete_sequence=["#0072B2"])
fig.update_xaxes(range=[0,100])
fig.update_yaxes(range=[0,10])
st.plotly_chart(fig, use_container_width=True)
st.markdown("""
**How to read this chart**
- Each dot represents one game record with both scores.
- The horizontal axis is the critic score out of 100; the vertical axis is the user score out of 10.
- Hover over a dot to identify its game and platform.

**Observations**
- The 640 complete records show a positive relationship between critic and user scores.
- The correlation is approximately 0.63, so the two ratings tend to increase together, but do not always agree.
- The findings exclude records without both scores and do not establish why players and critics rate games differently.
""")
st.caption(f"[Data source]({source})")
st.info("Data limitation: This historical dataset has missing ratings, incomplete dates and some unusual platform labels. Results describe only the included records, not every game or every player. The dataset does not contain individual reviewer identities or survey locations.")
