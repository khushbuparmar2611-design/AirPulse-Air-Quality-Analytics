import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="AirPulse | Air Quality Analytics", page_icon="🌍", layout="wide", initial_sidebar_state="expanded")

# Premium dark theme
BG, PANEL, TEXT, MUTED = "#0B1020", "#121A2B", "#F3F6FC", "#9AA8BD"
CYAN, BLUE, PURPLE, ORANGE, RED, GREEN = "#35D6D0", "#5B9BFF", "#A78BFA", "#FFB86B", "#FF6B7A", "#5BD6A2"
BORDER = "rgba(148,163,184,.16)"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{{font-family:'DM Sans',sans-serif}}
.stApp{{background:radial-gradient(circle at 85% 0%,rgba(53,214,208,.08),transparent 26%),radial-gradient(circle at 5% 20%,rgba(91,155,255,.07),transparent 25%),{BG};color:{TEXT}}}
[data-testid="stHeader"]{{background:rgba(11,16,32,.82)}}
[data-testid="stSidebar"]{{background:linear-gradient(180deg,#10192A,#0D1423);border-right:1px solid {BORDER}}}
[data-testid="stSidebar"] *{{color:{TEXT}}}
.block-container{{padding-top:2rem;padding-bottom:3rem;max-width:1500px}}
h1,h2,h3{{color:{TEXT}!important;letter-spacing:-.035em}}
p,label{{color:{MUTED}}}
div[data-testid="stMetric"]{{background:linear-gradient(145deg,#172236,#121A2B);border:1px solid {BORDER};border-radius:17px;padding:18px 20px;box-shadow:0 10px 28px rgba(0,0,0,.14);transition:transform .22s ease,border-color .22s ease;min-height:130px}}
div[data-testid="stMetric"]:hover{{transform:translateY(-4px);border-color:rgba(53,214,208,.55)}}
div[data-testid="stMetricLabel"] p{{color:{MUTED}!important;font-size:.88rem}}
div[data-testid="stMetricValue"]{{color:{TEXT}!important;font-weight:800}}
div[data-testid="stPlotlyChart"]{{background:rgba(18,26,43,.72);border:1px solid {BORDER};border-radius:17px;padding:10px 10px 2px;animation:fadeUp .5s ease both}}
div[data-testid="stDataFrame"]{{border:1px solid {BORDER};border-radius:14px;overflow:hidden}}
.hero{{background:linear-gradient(115deg,rgba(26,49,71,.96),rgba(18,26,43,.96) 58%,rgba(26,42,65,.96));border:1px solid rgba(53,214,208,.23);border-radius:24px;padding:30px 32px;margin-bottom:25px;position:relative;overflow:hidden;animation:fadeUp .6s ease both}}
.hero:after{{content:"";position:absolute;width:260px;height:260px;right:-80px;top:-120px;border-radius:50%;background:radial-gradient(circle,rgba(53,214,208,.20),transparent 68%);pointer-events:none}}
.eyebrow,.kicker{{color:{CYAN};text-transform:uppercase;letter-spacing:.15em;font-size:.72rem;font-weight:800;margin-bottom:8px}}
.hero-title{{color:{TEXT};font-size:clamp(2rem,4vw,3.1rem);line-height:1.08;font-weight:800;letter-spacing:-.055em;margin:0 0 12px}}
.hero-copy{{color:#B7C4D8;font-size:1rem;max-width:700px;margin:0}}
.section-title{{color:{TEXT};font-size:1.45rem;font-weight:800;letter-spacing:-.035em;margin:0 0 4px}}
.section-copy{{color:{MUTED};font-size:.9rem;margin-bottom:16px}}
.insight{{background:linear-gradient(145deg,#172236,#111A2B);border:1px solid {BORDER};border-left:3px solid {CYAN};border-radius:14px;padding:15px 17px;margin-bottom:11px;color:#DCE6F5;animation:fadeUp .5s ease both}}
.insight-label{{color:{CYAN};font-size:.72rem;font-weight:800;text-transform:uppercase;letter-spacing:.1em;margin-bottom:5px}}
.small-note{{color:{MUTED};font-size:.78rem}}
div.stButton>button,div.stDownloadButton>button{{border-radius:11px;border:1px solid rgba(53,214,208,.35);background:rgba(53,214,208,.10);color:{TEXT};font-weight:700;transition:all .2s ease}}
div.stButton>button:hover,div.stDownloadButton>button:hover{{border-color:{CYAN};background:rgba(53,214,208,.19);transform:translateY(-2px)}}
[data-baseweb="select"]>div,[data-baseweb="input"]>div{{background-color:#172236;border-color:{BORDER};border-radius:10px}}
hr{{border-color:{BORDER}}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
@media(prefers-reduced-motion:reduce){{*,*:before,*:after{{animation-duration:.01ms!important;transition-duration:.01ms!important}}}}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    data = pd.read_csv(Path(__file__).resolve().parent / "cleaned_air_quality.csv")
    if "date" not in data.columns:
        raise ValueError("The dataset must contain a 'date' column.")
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    numeric_columns = ["india_aqi", "pm2_5_mean", "pm10_mean", "no2_mean", "so2_mean", "o3_8h_max", "co_8h_max", "temperature_2m_mean", "relative_humidity_2m_mean", "wind_speed_10m_max", "precipitation_sum"]
    for column in numeric_columns:
        if column in data.columns:
            data[column] = pd.to_numeric(data[column], errors="coerce").replace([np.inf, -np.inf], np.nan)
    return data.dropna(subset=["date"]).copy()

try:
    df = load_data()
except FileNotFoundError:
    st.error("Could not find cleaned_air_quality.csv. Keep it in the same folder as app.py.")
    st.stop()
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

if df.empty:
    st.error("The dataset has no valid dated records.")
    st.stop()

def chart_style(fig, height=390):
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, Arial", color=TEXT, size=12),
        title=dict(font=dict(size=17, color=TEXT), x=.02, xanchor="left"),
        height=height, margin=dict(l=22,r=22,t=60,b=30),
        hoverlabel=dict(bgcolor="#172236",font_color=TEXT),
        legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(color="#C5D0E0")),
        xaxis=dict(showgrid=False,zeroline=False,linecolor=BORDER,tickfont=dict(color=MUTED)),
        yaxis=dict(showgrid=True,gridcolor="rgba(148,163,184,.12)",zeroline=False,tickfont=dict(color=MUTED)),
        transition=dict(duration=450,easing="cubic-in-out")
    )
    return fig

def plot(fig, key):
    st.plotly_chart(chart_style(fig), use_container_width=True,
                    config={"displaylogo":False,"responsive":True}, key=key)

def heading(kicker, title, copy):
    st.markdown(f'<div class="kicker">{kicker}</div><div class="section-title">{title}</div><div class="section-copy">{copy}</div>', unsafe_allow_html=True)

def insight(label, message):
    st.markdown(f'<div class="insight"><div class="insight-label">{label}</div>{message}</div>', unsafe_allow_html=True)

# Sidebar navigation and filters
with st.sidebar:
    st.markdown(f'<div style="padding:8px 0 18px"><div style="font-size:2rem">🌍</div><div style="font-size:1.25rem;font-weight:800;color:{TEXT}">AIRPULSE</div><div style="font-size:.72rem;letter-spacing:.13em;color:{CYAN};font-weight:700">AIR QUALITY INTELLIGENCE</div></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("#### Workspace")
    page = st.radio("Navigate", ["Overview","AQI Trends","Pollutant Analysis","Weather Analysis","Insights & Data"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown("#### Filters")
    city_values = sorted(df["city"].dropna().astype(str).unique()) if "city" in df.columns else []
    selected_city = st.selectbox("City", ["All cities"] + city_values)
    min_date, max_date = df["date"].min().date(), df["date"].max().date()
    date_selection = st.date_input("Date range", value=(min_date,max_date), min_value=min_date,max_value=max_date)
    st.markdown("---")
    st.markdown(f'<div class="small-note">Dataset range<br><b style="color:{TEXT}">{min_date:%d %b %Y} — {max_date:%d %b %Y}</b></div><div class="small-note" style="margin-top:12px">Built with Streamlit & Plotly</div>', unsafe_allow_html=True)

if not isinstance(date_selection,(tuple,list)) or len(date_selection)!=2:
    st.info("Please select both a start date and an end date."); st.stop()
start_date,end_date=date_selection
if start_date>end_date:
    st.error("Start date cannot be after end date."); st.stop()

filtered_df=df[(df["date"].dt.date>=start_date)&(df["date"].dt.date<=end_date)].copy()
if selected_city!="All cities" and "city" in filtered_df.columns:
    filtered_df=filtered_df[filtered_df["city"].astype(str)==selected_city]
if filtered_df.empty:
    st.warning("No records match these filters. Choose another city or date range."); st.stop()

st.markdown("""
<div class="hero">
  <div class="eyebrow">Environmental intelligence • India</div>
  <div class="hero-title">Air Quality, <span style="color:#35D6D0">In Focus.</span></div>
  <p class="hero-copy">Explore pollution patterns across Indian cities, understand pollutant behaviour, and investigate how weather conditions relate to air quality.</p>
</div>
""",unsafe_allow_html=True)

aqi_ok="india_aqi" in filtered_df.columns
avg_aqi=filtered_df["india_aqi"].mean() if aqi_ok else np.nan
max_aqi=filtered_df["india_aqi"].max() if aqi_ok else np.nan
city_count=filtered_df["city"].nunique() if "city" in filtered_df.columns else 0

if page=="Overview":
    heading("Live snapshot","Air quality overview","A quick summary of the selected dataset and filters.")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Total observations",f"{len(filtered_df):,}")
    c2.metric("Average AQI",f"{avg_aqi:.1f}" if pd.notna(avg_aqi) else "N/A")
    c3.metric("Cities covered",f"{city_count:,}")
    c4.metric("Highest AQI",f"{max_aqi:.0f}" if pd.notna(max_aqi) else "N/A")
    st.markdown("<br>",unsafe_allow_html=True)
    left,right=st.columns([1.45,1])
    with left:
        heading("Trend monitor","AQI over time","Daily average AQI for the selected period.")
        if aqi_ok:
            daily=filtered_df.groupby("date",as_index=False)["india_aqi"].mean().dropna(subset=["india_aqi"])
            if not daily.empty:
                fig=px.area(daily,x="date",y="india_aqi",color_discrete_sequence=[CYAN],labels={"date":"Date","india_aqi":"Average AQI"})
                fig.update_traces(line=dict(width=2.5,color=CYAN),fillcolor="rgba(53,214,208,.13)",hovertemplate="%{x|%d %b %Y}<br>AQI: %{y:.1f}<extra></extra>")
                plot(fig,"overview_trend")
            else:
                st.info("No valid AQI measurements available.")
        else: st.info("The dataset does not contain 'india_aqi'.")
    with right:
        heading("Category mix","AQI category distribution","Records by AQI category.")
        
        if "india_aqi_category" in filtered_df.columns:

            cat = (
                filtered_df["india_aqi_category"]
                .dropna()
                .value_counts()
                .reset_index()
            )

            cat.columns = ["Category", "Records"]

            if not cat.empty:

                # Calculate category percentages
                total = cat["Records"].sum()
                cat["Percentage"] = (
                    cat["Records"] / total * 100
                ).round(2)

                # Dominant category
                dominant = cat.iloc[0]

                st.markdown("### 📊 Category Insights")

                m1, m2, m3 = st.columns(3)

                m1.metric(
                    "Dominant Category",
                    dominant["Category"]
                )

                m2.metric(
                    "Total Categories",
                    len(cat)
                )

                m3.metric(
                    "Largest Category Share",
                    f"{dominant['Percentage']:.2f}%"
                )

                # Interactive donut chart
                fig = px.pie(
                    cat,
                    names="Category",
                    values="Records",
                    hole=0.65,
                    color_discrete_sequence=[
                        CYAN, BLUE, PURPLE,
                        ORANGE, RED, GREEN
                    ],
                    custom_data=["Percentage"]
                )

                fig.update_traces(
                    textposition="outside",
                    textinfo="label+percent",
                    pull=[0.04] + [0] * (len(cat)-1),
                    hovertemplate=(
                        "<b>%{label}</b><br>"
                        "Records: %{value:,}<br>"
                        "Share: %{customdata[0]:.2f}%"
                        "<extra></extra>"
                    )
                )

                fig.update_layout(
                    transition_duration=800,
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color=TEXT,
                    showlegend=True,
                    legend_title_text="AQI Categories",
                    margin=dict(t=35, b=35, l=35, r=35)
                )

                plot(fig, "overview_categories")

                # Automatic insight
                st.markdown("### 💡 Key Insight")

                st.info(
                    f"{dominant['Category']} is the most "
                    f"frequently recorded AQI category, "
                    f"representing {dominant['Percentage']:.2f}% "
                    f"of the selected observations."
                )

                # Download category report
                st.markdown("### 📥 Export Category Report")

                csv_data = cat.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="⬇️ Download Category Report",
                    data=csv_data,
                    file_name="aqi_category_report.csv",
                    mime="text/csv",
                    key="download_category_report"
                )

            else:
                st.info("No AQI category records available.")

        else:
            st.info(
                "The dataset does not contain "
                "'india_aqi_category'."
            )

    st.markdown("---")
    heading("City leaderboard","Cities with the highest average AQI","Ranking based on the currently selected records.")
    if aqi_ok and "city" in filtered_df.columns:
        city_summary=filtered_df.groupby("city",as_index=False)["india_aqi"].mean().dropna(subset=["india_aqi"]).sort_values("india_aqi",ascending=False).head(10).sort_values("india_aqi")
        if not city_summary.empty:
            fig=px.bar(city_summary,x="india_aqi",y="city",orientation="h",color="india_aqi",color_continuous_scale=["#35D6D0","#5B9BFF","#A78BFA","#FF6B7A"],labels={"india_aqi":"Average AQI","city":"City"})
            fig.update_layout(coloraxis_showscale=False); plot(fig,"overview_city_rank")
        else:
            st.info("No valid city AQI measurements available.")

elif page=="AQI Trends":
    heading("Historical patterns","AQI trend analysis","Explore changes over time and compare average air quality across cities.")
    if aqi_ok:
        granularity = st.radio("Trend grouping", ["Daily", "Monthly", "Yearly"], horizontal=True)
        temp = filtered_df.copy()
        temp["period"] = temp["date"].dt.to_period("M").dt.to_timestamp() if granularity == "Monthly" else temp["date"].dt.to_period("Y").dt.to_timestamp() if granularity == "Yearly" else temp["date"].dt.floor("D")
        trend = temp.groupby("period", as_index=False)["india_aqi"].mean().dropna(subset=["india_aqi"])
        if not trend.empty:
            fig = px.line(trend, x="period", y="india_aqi", markers=True, color_discrete_sequence=[CYAN], labels={"period":granularity,"india_aqi":"Average AQI"})
            fig.update_traces(line=dict(width=3), marker=dict(size=5))
            plot(fig,"trend_detail")
        else:
            st.info("No valid AQI measurements for the selected filters.")
        if "city" in filtered_df.columns:
            heading("Compare locations","City-wise AQI comparison","Select how many cities to include.")
            summary = filtered_df.groupby("city", as_index=False)["india_aqi"].mean().dropna(subset=["india_aqi"])
            if len(summary) > 1:
                n = st.slider("Number of cities", min_value=1, max_value=min(20,len(summary)), value=min(10,len(summary)))
            elif len(summary) == 1:
                n = 1
                st.info("Showing AQI for the selected city.")
            else:
                n = 0
                st.info("No valid city AQI data for the selected filters.")
            if n > 0:
                top = summary.nlargest(n,"india_aqi").sort_values("india_aqi")
                fig = px.bar(top,x="india_aqi",y="city",orientation="h",color="india_aqi",color_continuous_scale=["#35D6D0","#5B9BFF","#A78BFA","#FF6B7A"],labels={"india_aqi":"Average AQI","city":"City"})
                fig.update_layout(coloraxis_showscale=False)
                plot(fig,"trend_city_compare")
        else:
            st.info("City information is unavailable.")
    else:
        st.warning("The dataset does not contain 'india_aqi'.")
    if "india_aqi_category" in filtered_df.columns:
        heading("Category breakdown","AQI category distribution","Record counts by category.")
        cat = filtered_df["india_aqi_category"].value_counts().rename_axis("Category").reset_index(name="Records")
        if not cat.empty:
            fig = px.bar(cat,x="Category",y="Records",color="Category",color_discrete_sequence=[CYAN,BLUE,PURPLE,ORANGE,RED,GREEN])
            fig.update_layout(showlegend=False)
            plot(fig,"trend_category_bar")
        else:
            st.info("No AQI category records available.")


elif page=="Pollutant Analysis":

    heading(
        "Pollution composition",
        "Pollutant analysis",
        "Explore particulate matter and gaseous pollutant measurements."
    )

    particulate = [
        c for c in ["pm2_5_mean", "pm10_mean"]
        if c in filtered_df.columns
    ]

    gases = [
        c for c in ["no2_mean", "so2_mean", "o3_8h_max", "co_8h_max"]
        if c in filtered_df.columns
    ]

    options = particulate + gases

    if not options:
        st.warning("No supported pollutant columns are available.")

    else:

        # Prepare numeric pollutant data
        pollutant_data = filtered_df[options].apply(
            pd.to_numeric, errors="coerce"
        )

        averages = pollutant_data.mean().dropna()

        # Particulate matter
        a, b = st.columns(2)

        with a:
            heading(
                "Particulate matter",
                "PM2.5 vs PM10",
                "Average particulate matter measurements."
            )

            if particulate and pollutant_data[particulate].notna().any().any():
                data = pollutant_data[particulate].mean().dropna()
                data = data.rename_axis("Pollutant").reset_index(
                    name="Average value"
                )

                fig = px.bar(
                    data,
                    x="Pollutant",
                    y="Average value",
                    color="Pollutant",
                    text_auto=".2f",
                    color_discrete_sequence=[CYAN, BLUE]
                )

                fig.update_layout(
                    showlegend=False,
                    transition_duration=800,
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color=TEXT
                )

                fig.update_traces(
                    marker_line_width=0,
                    textposition="outside"
                )

                plot(fig, "particulate")

            else:
                st.info("No valid particulate matter measurements available.")

        # Gaseous pollutants
        with b:
            heading(
                "Gaseous pollutants",
                "Gas measurements",
                "Average levels of available gaseous pollutants."
            )

            if gases and pollutant_data[gases].notna().any().any():
                data = pollutant_data[gases].mean().dropna()
                data = data.rename_axis("Pollutant").reset_index(
                    name="Average value"
                )

                fig = px.bar(
                    data,
                    x="Pollutant",
                    y="Average value",
                    color="Pollutant",
                    text_auto=".2f",
                    color_discrete_sequence=[
                        PURPLE, BLUE, ORANGE, RED
                    ]
                )

                fig.update_layout(
                    showlegend=False,
                    transition_duration=800,
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font_color=TEXT
                )

                fig.update_traces(
                    marker_line_width=0,
                    textposition="outside"
                )

                plot(fig, "gases")

            else:
                st.info("No valid gaseous pollutant measurements available.")

        st.markdown("---")

        # Individual pollutant explorer
        heading(
            "Explore measurements",
            "Pollutant explorer",
            "Select an individual pollutant to study its distribution."
        )

        selected = st.selectbox(
            "Choose pollutant",
            options,
            format_func=lambda x: x.replace("_", " ").upper()
        )

        values = pollutant_data[selected].dropna()

        if not values.empty:

            st.markdown("### 📊 Measurement Statistics")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Average", f"{values.mean():.2f}")
            c2.metric("Median", f"{values.median():.2f}")
            c3.metric("Maximum", f"{values.max():.2f}")
            c4.metric("Minimum", f"{values.min():.2f}")

            # Distribution chart
            heading(
                "Distribution",
                f"{selected.replace('_', ' ').upper()} distribution",
                "Understand how pollutant measurements are spread."
            )

            fig = px.histogram(
                pd.DataFrame({selected: values}),
                x=selected,
                nbins=45,
                color_discrete_sequence=[CYAN],
                labels={selected: "Pollutant measurement"}
            )

            fig.update_layout(
                transition_duration=800,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color=TEXT,
                bargap=0.08
            )

            plot(fig, "pollutant_distribution")

            # Automatic insight
            st.markdown("### 💡 Pollutant Insight")

            st.info(
                f"The selected pollutant is "
                f"{selected.replace('_', ' ').upper()}. "
                f"Its average measurement is {values.mean():.2f}, "
                f"with a median of {values.median():.2f}. "
                f"The recorded values range from "
                f"{values.min():.2f} to {values.max():.2f}."
            )

            # Download report
            st.markdown("### 📥 Download Pollutant Report")

            report = pollutant_data.describe().T.reset_index()
            report = report.rename(columns={"index": "Pollutant"})

            csv_report = report.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download Pollutant Report",
                data=csv_report,
                file_name="pollutant_analysis_report.csv",
                mime="text/csv",
                key="pollutant_report"
            )

        else:
            st.warning("No valid measurements available for this pollutant.")



elif page=="Weather Analysis":

    heading(
        "Atmospheric relationships",
        "Weather & Air Quality",
        "Explore how weather conditions relate to PM2.5 pollution levels."
    )

    labels = {
        "temperature_2m_mean": "Average Temperature (°C)",
        "relative_humidity_2m_mean": "Relative Humidity (%)",
        "wind_speed_10m_max": "Maximum Wind Speed",
        "precipitation_sum": "Precipitation"
    }

    weather = [
        c for c in labels if c in filtered_df.columns
    ]

    if "pm2_5_mean" not in filtered_df.columns or not weather:

        st.warning(
            "Weather analysis requires PM2.5 and at least "
            "one supported weather measurement."
        )

    else:

        # Select weather parameter
        heading(
            "Parameter selection",
            "Choose a weather condition",
            "Select a parameter to investigate its relationship with PM2.5."
        )

        choice = st.selectbox(
            "Weather parameter",
            weather,
            format_func=lambda x: labels[x]
        )

        # Prepare numeric data
        pair = filtered_df[
            [choice, "pm2_5_mean"]
        ].apply(
            pd.to_numeric, errors="coerce"
        ).dropna()

        if len(pair) < 2:

            st.warning(
                "Not enough valid observations for correlation analysis."
            )

        else:

            corr = pair[choice].corr(
                pair["pm2_5_mean"]
            )

            # Correlation classification
            if pd.isna(corr):
                relationship = "Unavailable"
                explanation = "Correlation could not be calculated."
            elif corr >= 0.5:
                relationship = "Strong Positive"
                explanation = "Both variables tend to increase together."
            elif corr > 0:
                relationship = "Weak Positive"
                explanation = "A slight positive association is observed."
            elif corr <= -0.5:
                relationship = "Strong Negative"
                explanation = "Higher values of one variable tend to be associated with lower values of the other."
            elif corr < 0:
                relationship = "Weak Negative"
                explanation = "A slight negative association is observed."
            else:
                relationship = "No Linear Correlation"
                explanation = "No linear relationship is observed in this sample."

            st.markdown("### 📊 Correlation Overview")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Correlation Coefficient",
                f"{corr:.3f}" if pd.notna(corr) else "N/A"
            )

            c2.metric(
                "Relationship",
                relationship
            )

            c3.metric(
                "Valid Observations",
                f"{len(pair):,}"
            )

            st.info(explanation)

            st.caption(
                "Correlation measures association, not causation."
            )

            st.markdown("---")

            # Scatter plot
            heading(
                "Interactive visualization",
                "Weather vs PM2.5",
                "Explore individual observations and their relationship."
            )

            scatter = filtered_df.copy()

            scatter[choice] = pd.to_numeric(
                scatter[choice], errors="coerce"
            )

            scatter["pm2_5_mean"] = pd.to_numeric(
                scatter["pm2_5_mean"], errors="coerce"
            )

            scatter = scatter.dropna(
                subset=[choice, "pm2_5_mean"]
            )

            if len(scatter) > 7000:
                scatter = scatter.sample(
                    7000, random_state=42
                )

            hover = [
                c for c in ["city", "date"]
                if c in scatter.columns
            ]

            fig = px.scatter(
                scatter,
                x=choice,
                y="pm2_5_mean",
                opacity=0.55,
                color_discrete_sequence=[CYAN],
                labels={
                    choice: labels[choice],
                    "pm2_5_mean": "PM2.5 Concentration"
                },
                hover_data=hover
            )

            fig.update_traces(
                marker=dict(size=7)
            )

            fig.update_layout(
                transition_duration=800,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color=TEXT
            )

            plot(fig, "weather_scatter")

            st.markdown("---")

            # Correlation heatmap
            heading(
                "Relationship overview",
                "Weather Correlation Matrix",
                "Compare correlations between weather measurements and PM2.5."
            )

            matrix = filtered_df[
                weather + ["pm2_5_mean"]
            ].apply(
                pd.to_numeric, errors="coerce"
            ).corr()

            fig = px.imshow(
                matrix,
                text_auto=".2f",
                aspect="auto",
                color_continuous_scale=[
                    "#FF7185",
                    "#172236",
                    "#35D6D0"
                ],
                zmin=-1,
                zmax=1,
                labels=dict(
                    color="Correlation"
                )
            )

            fig.update_layout(
                transition_duration=800,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color=TEXT
            )

            plot(fig, "weather_matrix")

            st.markdown("---")

            # Download correlation report
            heading(
                "Export analysis",
                "Download Weather Report",
                "Save the correlation results for further analysis."
            )

            report = matrix.reset_index()

            csv_report = report.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download Weather Correlation Report",
                data=csv_report,
                file_name="weather_correlation_report.csv",
                mime="text/csv",
                key="weather_report"
            )

            


elif page=="Insights & Data":
    heading(
        "What the data says",
        "Air quality insights",
        "Explore automatically generated findings from your selected cities and date range."
    )

    # AQI insights
    if aqi_ok and not filtered_df.empty:
        st.markdown("### 📊 AQI Overview")

        if "city" in filtered_df.columns:
            city_avg = (
                filtered_df.groupby("city")["india_aqi"]
                .mean()
                .dropna()
                .sort_values(ascending=False)
            )

            if not city_avg.empty:
                col1, col2 = st.columns(2)

                with col1:
                    insight(
                        "Highest average AQI",
                        f"{city_avg.index[0]} has the highest average AQI "
                        f"({city_avg.iloc[0]:.1f}) in the selected data."
                    )

                with col2:
                    insight(
                        "Lowest average AQI",
                        f"{city_avg.index[-1]} has the lowest average AQI "
                        f"({city_avg.iloc[-1]:.1f}) in the selected data."
                    )

                city_report = city_avg.reset_index()
                city_report.columns = ["City", "Average AQI"]

                fig = px.bar(
                    city_report.head(10).sort_values("Average AQI"),
                    x="Average AQI",
                    y="City",
                    orientation="h",
                    title="Top 10 cities by average AQI",
                    color="Average AQI",
                    color_continuous_scale=["#22D3EE", "#8B5CF6", "#F97316"]
                )
                fig.update_layout(coloraxis_showscale=False)
                plot(fig, "insights_city_aqi")

        if "india_aqi_category" in filtered_df.columns:
            categories = filtered_df["india_aqi_category"].dropna()
            counts = categories.value_counts()

            if not counts.empty:
                most_common = counts.index[0]
                share = counts.iloc[0] / len(categories) * 100

                insight(
                    "Most frequent AQI category",
                    f"{most_common} is the most frequent category, "
                    f"accounting for {share:.1f}% of categorized records."
                )

    elif filtered_df.empty:
        st.warning("No records are available for the selected filters.")
    else:
        st.info("AQI-based insights are unavailable because 'india_aqi' is missing.")

    st.markdown("---")

    # Dominant pollutant insights
    heading(
        "Pollutant observations",
        "What contributes to air pollution?",
        "Understand which pollutants appear most frequently in the dataset."
    )

    if "dominant_pollutant" in filtered_df.columns:
        pollutant_counts = (
            filtered_df["dominant_pollutant"]
            .dropna()
            .astype(str)
            .value_counts()
        )

        if not pollutant_counts.empty:
            col1, col2 = st.columns(2)

            with col1:
                insight(
                    "Most common dominant pollutant",
                    f"{pollutant_counts.index[0]} appears most frequently "
                    f"({pollutant_counts.iloc[0]:,} records)."
                )

            with col2:
                insight(
                    "Pollutants identified",
                    f"{len(pollutant_counts)} different pollutant categories "
                    "were identified."
                )

            pollutant_report = pollutant_counts.reset_index()
            pollutant_report.columns = ["Pollutant", "Records"]

            fig = px.pie(
                pollutant_report,
                names="Pollutant",
                values="Records",
                hole=0.58,
                title="Dominant pollutant distribution",
                color_discrete_sequence=[
                    CYAN, PURPLE, ORANGE, BLUE, GREEN, RED
                ]
            )
            fig.update_traces(
                textposition="inside",
                textinfo="label+percent"
            )
            plot(fig, "insights_pollutants")
    else:
        st.info("Dominant pollutant information is not available.")

    st.markdown("---")

    # Download section
    heading(
        "Export your analysis",
        "Download reports",
        "Save the filtered dataset and summary for future reference."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "⬇️ Download filtered dataset",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="air_quality_filtered_data.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        report = [
            "AIR QUALITY ANALYTICS REPORT",
            "=" * 35,
            f"Date range: {start_date} to {end_date}",
            f"Selected city: {selected_city}",
            f"Total records: {len(filtered_df):,}",
            f"Cities covered: {city_count}",
        ]

        if aqi_ok and not filtered_df["india_aqi"].dropna().empty:
            report.extend([
                f"Average AQI: {filtered_df['india_aqi'].mean():.2f}",
                f"Highest AQI: {filtered_df['india_aqi'].max():.2f}",
                f"Lowest AQI: {filtered_df['india_aqi'].min():.2f}",
            ])

        st.download_button(
            "⬇️ Download summary report",
            data="\n".join(report),
            file_name="air_quality_summary.txt",
            mime="text/plain",
            use_container_width=True
        )

    st.markdown("---")

    # Dataset preview
    heading(
        "Explore the records",
        "Filtered dataset preview",
        "View the first 100 records based on your selected filters."
    )

    st.caption(f"Showing {min(100, len(filtered_df)):,} of {len(filtered_df):,} records.")

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True,
        hide_index=True
    )
