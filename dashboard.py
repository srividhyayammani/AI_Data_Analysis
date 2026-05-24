import streamlit as st
import pandas as pd


st.title(
    "AI Data Analysis Dashboard"
)

df = pd.read_csv(    r"C:\Users\user\Downloads\amazon.csv\amazon.csv"

)


st.write(df.head())