import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import time

st.title("Nintendo Game Ratings Dashboard")
st.caption("Nintendo Game Ratings | Data Visualization Portfolio")

# Lab 4.3: cache, sidebar controls, boolean mask, metrics and columns.
@st.cache_data
def load_data():
    df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "nintendo_ratings.csv")
    df["year"] = pd.to_datetime(df["date"], format="%b %d, %Y", errors="coerce").dt.year
    return df, time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())

df, refreshed = load_data()
source = "https://github.com/parkernisbet/nintendo-game-ratings/blob/main/nintendo_ratings.csv"
st.caption(f"[Dataset source]({source}) | Last refreshed (CSV loaded): {refreshed}")
st.write("Choose platforms and years to explore the game records and available ratings. Both charts and all KPI cards update together.")

# Lab 4.3: sidebar multiselect and range slider.
with st.sidebar:
    st.title("Nintendo filters")
    platform_choice = st.multiselect("Platform", options=sorted(df["platform"].unique()), default=sorted(df["platform"].unique()))
    year_range = st.slider("Release year", min_value=1996, max_value=2021, value=(1996, 2021))

mask = (df["platform"].isin(platform_choice) & df["year"].between(year_range[0], year_range[1]))
filtered = df[mask]
if filtered.empty:
    st.warning("No records for these filters. Select another platform or year range.")
    st.stop()

# Lab 4.3: three equal KPI columns.
st.header("Ratings overview")
k1, k2, k3 = st.columns(3)
k1.metric("Game records", f"{len(filtered):,}")
critic = filtered["meta_score"].mean()
user = filtered["user_score"].mean()
k2.metric("Average critic score / 100", f"{critic:.1f}" if pd.notna(critic) else "N/A")
k3.metric("Average user score / 10", f"{user:.2f}" if pd.notna(user) else "N/A")

# Both visuals use the same filtered DataFrame.
left, right = st.columns(2)
with left:
    st.subheader("Game records by year")
    yearly = filtered.groupby("year", as_index=False).size()
    fig = px.line(yearly, x="year", y="size", markers=True, title="Records by listed release year", labels={"year":"Release year", "size":"Game records"}, color_discrete_sequence=["#0072B2"])
    fig.update_yaxes(rangemode="tozero")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Game records by platform")
    top = filtered["platform"].value_counts().reset_index()
    top.columns = ["platform", "count"]
    fig = px.bar(top, x="platform", y="count", text="count", title="Records by selected platform", labels={"platform":"Platform", "count":"Game records"}, color_discrete_sequence=["#E69F00"])
    st.plotly_chart(fig, use_container_width=True)

# Insights update when filters change.
st.header("Insights")
peak = yearly.loc[yearly["size"].idxmax()]
st.write(f"- The selected data contains {len(filtered):,} game records across {filtered['platform'].nunique()} platform labels.")
st.write(f"- The platform with the most records in this selection is {top.iloc[0]['platform']} ({top.iloc[0]['count']} records). Ties may occur.")
st.write(f"- The highest year count in this selection is {int(peak['size'])} records in {int(peak['year'])}. Ties may occur.")
st.write(f"- {filtered['meta_score'].isna().sum()} critic scores and {filtered['user_score'].isna().sum()} user scores are missing in this selection. Averages exclude missing scores.")
st.write("- The full file contains 31 records with incomplete release dates; those are excluded from this date-filtered dashboard. Counts reflect dataset coverage, not sales or all Nintendo releases.")

# Lab 4.3: an expander for supporting information.
with st.expander("View filtered data"):
    st.dataframe(filtered[["title", "platform", "year", "meta_score", "user_score"]], use_container_width=True)
