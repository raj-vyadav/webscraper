import streamlit as st
import pandas as pd

df = pd.read_csv("jobs.csv")
st.title("linkedin Job Listings")

st.dataframe(df) # showing all jobs in filterable table

# showing no. of jobs per company
st.subheader("jobs per company")
st.bar_chart(df["company"].value_counts())

# showing no. of jobs per location
st.subheader("jobs per location")
st.bar_chart(df["location"].value_counts())

