import streamlit as st
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go

st.title("Nintendo Video Games")

df = pd.read_csv("streamlit_DSML/data/nintendo_ratings.csv")

st.dataframe(df.head())

df['date'] = pd.to_datetime(df['date'], errors='coerce')

years = df.groupby(df['date'].dt.year)['title'].count()
missing = df[['meta_score', 'user_score']].isnull().sum()
platforms = df['platform'].value_counts()


fig = make_subplots(rows=2, cols=2, subplot_titles=("Games by Release Year", "Missing Ratings",
"Critic vs User Ratings", "Games by Console"),
             specs=[[{}, {},], [{}, {'type': 'domain'}]])

# Bar Chart
fig.add_trace(go.Bar(x=['Critic Score', 'User Score'], y=missing.values, name='Bar Chart'), row=1, col=2)

# Scatter Plot 
fig.add_trace(go.Scatter(x=df['meta_score'], y=df['user_score'], mode='markers', name='Scatter Plot'), row=2, col=1)

#  Pie Chart 
fig.add_trace(go.Pie(values=platforms.values, labels=platforms.index, name='Pie Chart', hoverinfo="label+percent+name",), row=2,col=2)

# Update layout
fig.update_layout(height=800, width=800, title_text="Nintendo Game Ratings")

st.plotly_chart(fig, use_container_width=True)

#writing comments under the graphs
st.write("Bar Chart: We are focusing on the missing ratings in the data that was collected cause you can see that there was a lot of ratings missing. It shows the crtic score and the user score in the bar graph.")
st.write("Scatter Plot: It also shows the critic rating and the users rating.")
st.write("Pie Chart: In this pie chart you see the different colors of the consoles that were used for these games.")
