
# 🌍 AirPulse | Air Quality Analytics Dashboard

An interactive data analytics dashboard designed to explore air pollution patterns, AQI trends, pollutant concentrations and weather relationships across Indian cities.

## 📌 Project Overview

AirPulse transforms historical air quality and weather data into meaningful insights through interactive visualizations, statistical analysis and downloadable reports.

## 🚀 Live Dashboard

[Launch AirPulse](https://airpulse-air-quality-analytics-fghkruwdic6qbbvqkogcvn.streamlit.app/)

## 🎯 Project Objectives

- Analyze historical Air Quality Index (AQI) trends.
- Compare air quality across Indian cities.
- Identify frequently recorded dominant pollutants.
- Explore relationships between weather and pollution.
- Present environmental data through an interactive dashboard.

## 📊 Dataset Information

| Attribute | Details |
|---|---|
| Total observations | 77,400 |
| Total cities | 50 |
| Total features | 36 |
| Start date | 5 August 2022 |
| End date | 30 October 2026 |
| File format | CSV |
| Source | Kaggle |

## ✨ Key Features

### 1. Overview
- Dynamic KPI cards
- AQI trend visualization
- Interactive AQI category distribution
- City-wise AQI leaderboard

### 2. AQI Trends
- Daily, monthly and yearly analysis
- City-wise comparison
- AQI category breakdown

### 3. Pollutant Analysis
- PM2.5 and PM10 analysis
- Gaseous pollutant analysis
- Interactive pollutant explorer
- Descriptive statistics
- Distribution visualization

### 4. Weather Analysis
- Weather and PM2.5 relationships
- Correlation coefficients
- Interactive scatter plots
- Correlation heatmap

### 5. Insights & Data
- Automatically generated insights
- Dominant pollutant distribution
- Downloadable CSV and TXT reports
- Filtered dataset preview

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- HTML & CSS
- TOML

## 🔄 Project Workflow

Data Collection
→ Data Cleaning
→ Exploratory Data Analysis
→ Statistical Analysis
→ Interactive Visualization
→ Dashboard Development
→ Insight Generation

## 📁 Project Structure

    AirPulse/
    ├── app.py
    ├── cleaned_air_quality.csv
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    ├── .streamlit/
    │   └── config.toml
    └── screenshots/

## 🚀 Installation and Usage

### Install dependencies

    pip install -r requirements.txt

### Run the application

    streamlit run app.py

The dashboard will open in your web browser.

## 🎨 Dashboard Design

- Premium dark theme
- Responsive layout
- Interactive Plotly charts
- Animated UI elements
- Dynamic city and date filters
- Downloadable analytical reports


## 📷 Dashboard Screenshots

### 🌍 Air Quality Overview
![Overview](screenshots/overview.png)
![Overview Details](screenshots/overview_2.png)

### 📈 AQI Trend Analysis
![AQI Trends](screenshots/aqi_trends_2.png)

### 🏭 Pollutant Analysis
![Pollutant Analysis](screenshots/pollutant_analysis.png)
![Pollutant Explorer](screenshots/pollutant_analysis_2.png)
![Pollutant Statistics](screenshots/pollutant_analysis_3.png)

### 🌦️ Weather Analysis
![Weather Analysis](screenshots/weather_analysis.png)
![Correlation Heatmap](screenshots/weather_analysis_2.png)

### 💡 Insights & Data
![Insights](screenshots/insights.png)
![Data and Reports](screenshots/insights_2.png)


## 📈 Future Enhancements

- AQI forecasting using machine learning
- Real-time air quality API integration
- Geographical pollution maps
- Automated environmental reports

## ⚠️ Limitations

- Analysis depends on the available historical dataset.
- Correlation does not establish causation.
- The dashboard does not currently provide live AQI readings.


## 📚 Dataset Source & Attribution

- **Dataset:** India Daily Weather & Air Quality (Auto-Updated)
- **Creator:** akshaykarthickms007
- **Platform:** Kaggle
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

[Original Dataset](https://www.kaggle.com/datasets/akshaykarthickms007/india-daily-weather-and-air-quality)

[License Information](https://creativecommons.org/licenses/by/4.0/)

The original datasets were cleaned, merged and processed
for exploratory data analysis, statistical analysis and
interactive dashboard development.

The cleaned dataset is provided as
`cleaned_air_quality.csv`.

## 👩‍💻 Author

**Khushbu Parmar**

B.Sc. Data Science Student

Interests: Data Analytics, Machine Learning and Dashboard Development.
