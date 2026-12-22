
import streamlit as st
import pandas as pd

st.set_page_config(page_title="HEALTHINSIGHT", page_icon="❤️", layout="wide")

st.title("❤️ HEALTHINSIGHT")
st.subheader("Healthcare Data Analytics and Visualization")

st.info("Educational data analysis only. Not intended for medical diagnosis.")

st.metric("Total Patient Records", 303)
st.metric("Average Age", "54.44")
st.metric("Average Cholesterol", "246.69")
st.metric("Average Blood Pressure", "131.69")
st.metric("Average Heart Rate", "149.61")

try:
    df = pd.read_csv("HEALTHINSIGHT_Cleaned_Dataset.csv")

    st.success("Dataset loaded successfully!")
    st.header("Dataset Overview")
    st.dataframe(df, use_container_width=True)

    st.header("Data Summary")
    st.write(df.describe())

    st.download_button(
        "Download Cleaned Dataset",
        df.to_csv(index=False),
        "HEALTHINSIGHT_Cleaned_Dataset.csv"
    )

except FileNotFoundError:
    st.error("Please upload the cleaned CSV file to the GitHub repository.")


