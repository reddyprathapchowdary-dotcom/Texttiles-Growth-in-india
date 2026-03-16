import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Textiles Industry Growth in India")

st.write("This dashboard shows the growth of the Indian textiles industry over the years.")

# Sample Data
data = {
    "Year": [2018, 2019, 2020, 2021, 2022, 2023],
    "Export_Value_Billion_USD": [37, 38, 36, 41, 44, 47],
    "Employment_Million": [45, 46, 45, 47, 48, 50]
}

df = pd.DataFrame(data)

# Show Data
st.subheader("Textiles Growth Data")
st.dataframe(df)

# Bar Chart
st.subheader("Export Growth (Billion USD)")
fig, ax = plt.subplots()
ax.bar(df["Year"], df["Export_Value_Billion_USD"])
ax.set_xlabel("Year")
ax.set_ylabel("Export Value (Billion USD)")
st.pyplot(fig)

# Line Chart
st.subheader("Employment Growth (Millions)")
fig2, ax2 = plt.subplots()
ax2.plot(df["Year"], df["Employment_Million"], marker="o")
ax2.set_xlabel("Year")
ax2.set_ylabel("Employment (Million People)")
st.pyplot(fig2)

# Insights
st.subheader("Insights")
st.write("""
- The textile industry is one of the largest sectors in India.
- It provides employment to millions of people.
- Export values have increased steadily after 2020.
""")