import streamlit as st
from lead_scoring import load_and_score

st.set_page_config(page_title="AI-Based B2B Lead Finder", layout="wide")
st.title("AI-Based B2B Customer Lead Finder")
st.caption("Sample/fictional leads only — for portfolio learning.")

df = load_and_score()
industries = ["All"] + sorted(df["industry"].unique().tolist())
selected = st.selectbox("Filter by industry", industries)
if selected != "All":
    df = df[df["industry"] == selected]

columns = ["company", "industry", "city", "lead_score", "priority"]
st.dataframe(df[columns], use_container_width=True)
st.subheader("Lead score by company")
st.bar_chart(df.set_index("company")["lead_score"])
