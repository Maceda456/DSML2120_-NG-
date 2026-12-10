import streamlit as st

st.title("Future Work")
st.caption("Nintendo Game Ratings | Data Visualization Portfolio")

st.header("Possible next steps")
st.markdown("""
- Add a more recent video game dataset with additional platforms and horror games.
- Separate genres into individual categories so horror, action and other games can be compared.
- Investigate why critic and user scores are missing and compare the available ratings without treating blanks as zero.
- Test the dashboard with other users and improve accessibility, chart labels and layout based on their feedback.
""")

st.header("Reflection on Lab 4.3")
# Review these draft reflections against your actual paper prototype before submission.
st.markdown("""
- I used the idea of sidebar filters from the dashboard design exercise, adapting the controls to platforms and release years.
- The KPI cards now summarize game records and average ratings rather than the measures in the earlier tutoring dashboard.
- The final design uses linked charts so viewers can explore a selected group of games and read the findings alongside the charts.
""")
