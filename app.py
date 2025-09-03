import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------
# Load Data
# -----------------------
@st.cache_data
def load_data():
    df = pd.read_csv("covid_19_clean_complete.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# -----------------------
# Sidebar - User Inputs
# -----------------------
st.sidebar.title("COVID-19 Dashboard 🌍")
countries = sorted(df['Country/Region'].unique())
country = st.sidebar.selectbox("Select Country", countries)


# -----------------------
# Filter Data
# -----------------------
country_df = df[df['Country/Region'] == country].groupby("Date").sum().reset_index()

st.title(f"COVID-19 Data for {country}")

# -----------------------
# Daily vs Cumulative Cases
# -----------------------
st.subheader("Daily vs Cumulative Cases")

country_df['Daily Confirmed'] = country_df['Confirmed'].diff().fillna(0)

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Daily
ax[0].plot(country_df['Date'], country_df['Daily Confirmed'], color="orange")
ax[0].set_title("Daily New Cases")
ax[0].set_xlabel("Date")
ax[0].set_ylabel("Cases")

# Cumulative
ax[1].plot(country_df['Date'], country_df['Confirmed'], color="blue")
ax[1].set_title("Cumulative Cases")
ax[1].set_xlabel("Date")
ax[1].set_ylabel("Total Cases")

st.pyplot(fig)

# -----------------------
# Daily vs Cumulative Deaths
# -----------------------
st.subheader("Daily vs Cumulative Deaths")

country_df['Daily Deaths'] = country_df['Deaths'].diff().fillna(0)

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Daily
ax[0].plot(country_df['Date'], country_df['Daily Deaths'], color="red")
ax[0].set_title("Daily New Deaths")
ax[0].set_xlabel("Date")
ax[0].set_ylabel("Deaths")

# Cumulative
ax[1].plot(country_df['Date'], country_df['Deaths'], color="black")
ax[1].set_title("Cumulative Deaths")
ax[1].set_xlabel("Date")
ax[1].set_ylabel("Total Deaths")

st.pyplot(fig)

# -----------------------
# Key Insights
# -----------------------
st.subheader("Summary (Latest Numbers)")
latest = country_df.iloc[-1]
st.write(f"📅 Date: {latest['Date'].date()}")
st.write(f"🦠 Total Cases: {int(latest['Confirmed']):,}")
st.write(f"💀 Total Deaths: {int(latest['Deaths']):,}")
st.write(f"😊 Recovered: {int(latest['Recovered']):,}")
