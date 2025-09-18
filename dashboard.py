import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("jobs_output.csv")

st.title("Job Market Skills Dashboard")
st.write("Analyze top skills for Python Developer roles in Dublin")

# Top skills bar chart
skill_counts = {}
for skills in df["skills"]:
    for skill in eval(skills):
        skill_counts[skill] = skill_counts.get(skill, 0) + 1

skill_df = pd.DataFrame(skill_counts.items(), columns=[
                        "Skill", "Count"]).sort_values(by="Count", ascending=False)
fig = px.bar(skill_df, x="Skill", y="Count",
             color="Count", title="Top Skills Demand")
st.plotly_chart(fig)
