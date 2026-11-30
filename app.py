
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Marketing Analytics | Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #172554;
    font-weight: 800;
}

h2, h3 {
    color: #1E293B;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
}

div[data-testid="stMetricValue"] {
    color: #172554;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv("Dataset/cleaned_marketing_data.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

try:
    data = load_data()
except FileNotFoundError:
    st.error(
        "Dataset not found. Please run analysis.py first "
        "to generate cleaned_marketing_data.csv."
    )
    st.stop()


# ==========================================
# 3. DASHBOARD HEADER
# ==========================================

st.title("📊 Marketing Performance Dashboard")

st.markdown(
    "Monitor advertising campaigns, customer engagement, "
    "conversions and business performance."
)

st.divider()


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

st.sidebar.subheader("Select Campaign Filters")

available_channels = sorted(data["Channel"].unique())

selected_channels = st.sidebar.multiselect(
    "Marketing Channels",
    available_channels,
    default=available_channels
)

available_campaigns = sorted(data["Campaign"].unique())

selected_campaigns = st.sidebar.multiselect(
    "Campaigns",
    available_campaigns,
    default=available_campaigns
)

start_date = data["Date"].min().date()
end_date = data["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(start_date, end_date),
    min_value=start_date,
    max_value=end_date
)

st.sidebar.divider()

st.sidebar.caption(
    "Marketing Performance Dashboard | SkillOrbit Capstone"
)


# ==========================================
# 5. FILTER DATA
# ==========================================

if len(selected_dates) == 2:

    filtered_data = data[
        (data["Channel"].isin(selected_channels)) &
        (data["Campaign"].isin(selected_campaigns)) &
        (data["Date"].dt.date >= selected_dates[0]) &
        (data["Date"].dt.date <= selected_dates[1])
    ].copy()

else:
    filtered_data = data[
        (data["Channel"].isin(selected_channels)) &
        (data["Campaign"].isin(selected_campaigns))
    ].copy()


if filtered_data.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# ==========================================
# 6. CALCULATE KPIs
# ==========================================

impressions = filtered_data["Impressions"].sum()
clicks = filtered_data["Clicks"].sum()
conversions = filtered_data["Conversions"].sum()
revenue = filtered_data["Revenue"].sum()
spend = filtered_data["Ad_Spend"].sum()

ctr = clicks / impressions * 100 if impressions else 0

conversion_rate = (
    conversions / clicks * 100 if clicks else 0
)

roi = (
    (revenue - spend) / spend * 100 if spend else 0
)

cost_per_conversion = (
    spend / conversions if conversions else 0
)


# ==========================================
# 7. KPI CARDS
# ==========================================

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Impressions", f"{impressions:,}")
col2.metric("Total Clicks", f"{clicks:,}")
col3.metric("Total Conversions", f"{conversions:,}")
col4.metric("Total Revenue", f"₹{revenue:,.0f}")

col5, col6, col7, col8 = st.columns(4)

col5.metric("Click Through Rate", f"{ctr:.2f}%")
col6.metric("Conversion Rate", f"{conversion_rate:.2f}%")
col7.metric("ROI", f"{roi:.2f}%")
col8.metric("Cost / Conversion", f"₹{cost_per_conversion:.2f}")

st.divider()


# ==========================================
# 8. CHANNEL-WISE ANALYSIS
# ==========================================

st.subheader("📈 Marketing Channel Analysis")

channel_summary = (
    filtered_data.groupby("Channel", as_index=False)
    .agg({
        "Impressions": "sum",
        "Clicks": "sum",
        "Conversions": "sum",
        "Ad_Spend": "sum",
        "Revenue": "sum"
    })
)

channel_summary["CTR"] = (
    channel_summary["Clicks"] /
    channel_summary["Impressions"] * 100
)

channel_summary["Conversion_Rate"] = (
    channel_summary["Conversions"] /
    channel_summary["Clicks"] * 100
)

channel_summary["ROI"] = (
    (channel_summary["Revenue"] -
     channel_summary["Ad_Spend"]) /
    channel_summary["Ad_Spend"] * 100
)

channel_summary["Cost_Per_Conversion"] = (
    channel_summary["Ad_Spend"] /
    channel_summary["Conversions"]
)


# ==========================================
# 9. REVENUE AND ROI CHARTS
# ==========================================

col1, col2 = st.columns(2)

with col1:

    revenue_chart = px.bar(
        channel_summary,
        x="Channel",
        y="Revenue",
        color="Channel",
        title="Revenue by Marketing Channel",
        text_auto=".2s",
        template="plotly_white"
    )

    st.plotly_chart(
        revenue_chart,
        use_container_width=True
    )

with col2:

    roi_chart = px.bar(
        channel_summary,
        x="Channel",
        y="ROI",
        color="Channel",
        title="ROI by Marketing Channel",
        text_auto=".2f",
        template="plotly_white"
    )

    st.plotly_chart(
        roi_chart,
        use_container_width=True
    )


# CHANNEL PERFORMANCE SUMMARY TABLE

st.subheader("📊 Detailed Channel Performance")

display_table = channel_summary.sort_values(
    by="Revenue",
    ascending=False
)

st.dataframe(
    display_table.round(2),
    width="stretch",
    hide_index=True
)


# ==========================================
# 10. CAMPAIGN PERFORMANCE
# ==========================================


# ==========================================
# CONVERSION FUNNEL ANALYSIS
# ==========================================

st.subheader("🔻 Marketing Conversion Funnel")

funnel_data = pd.DataFrame({
    "Stage": [
        "Impressions",
        "Clicks",
        "Conversions"
    ],
    "Count": [
        impressions,
        clicks,
        conversions
    ]
})

funnel_chart = px.funnel(
    funnel_data,
    x="Count",
    y="Stage",
    title="Customer Conversion Journey",
    color="Stage",
    template="plotly_white"
)

st.plotly_chart(
    funnel_chart,
    width="stretch"
)

# Funnel conversion rates

col1, col2 = st.columns(2)

col1.metric(
    "Impression to Click Rate",
    f"{ctr:.2f}%"
)

col2.metric(
    "Click to Conversion Rate",
    f"{conversion_rate:.2f}%"
)

st.subheader("🎯 Campaign Performance")

campaign_summary = (
    filtered_data.groupby("Campaign", as_index=False)
    .agg({
        "Revenue": "sum",
        "Conversions": "sum",
        "Ad_Spend": "sum"
    })
)

campaign_chart = px.bar(
    campaign_summary,
    x="Campaign",
    y="Revenue",
    color="Campaign",
    title="Revenue Generated by Campaign",
    text_auto=".2s",
    template="plotly_white"
)

st.plotly_chart(
    campaign_chart,
    use_container_width=True
)

# ==========================================
# CAMPAIGN PROFITABILITY ANALYSIS
# ==========================================

st.subheader("💰 Campaign Profitability Analysis")

profitability = (
    filtered_data.groupby("Campaign", as_index=False)
    .agg({
        "Revenue": "sum",
        "Ad_Spend": "sum",
        "Conversions": "sum",
        "Clicks": "sum"
    })
)

# Calculate campaign ROI
profitability["ROI"] = (
    (profitability["Revenue"] - profitability["Ad_Spend"])
    / profitability["Ad_Spend"].replace(0, float("nan"))
) * 100

# Calculate cost per conversion
profitability["Cost_Per_Conversion"] = (
    profitability["Ad_Spend"]
    / profitability["Conversions"].replace(0, float("nan"))
)

# Calculate conversion rate
profitability["Conversion_Rate"] = (
    profitability["Conversions"]
    / profitability["Clicks"].replace(0, float("nan"))
) * 100

# Display campaign profitability table
st.dataframe(
    profitability.round(2),
    width="stretch",
    hide_index=True
)

# Campaign ROI chart
roi_campaign_chart = px.bar(
    profitability,
    x="Campaign",
    y="ROI",
    color="Campaign",
    title="Return on Investment by Campaign",
    text_auto=".2f",
    template="plotly_white"
)

st.plotly_chart(
    roi_campaign_chart,
    width="stretch"
)


# ==========================================
# 11. REVENUE TREND
# ==========================================

st.subheader("📅 Revenue Trend")

daily_summary = (
    filtered_data.groupby("Date", as_index=False)
    ["Revenue"].sum()
)

trend_chart = px.line(
    daily_summary,
    x="Date",
    y="Revenue",
    markers=True,
    title="Daily Revenue Performance",
    template="plotly_white"
)

st.plotly_chart(
    trend_chart,
    width="stretch"
)


# ==========================================
# 12. BUSINESS INSIGHTS
# ==========================================

st.subheader("💡 Business Insights")

best_revenue = channel_summary.loc[
    channel_summary["Revenue"].idxmax()
]

best_roi = channel_summary.loc[
    channel_summary["ROI"].idxmax()
]

best_campaign = campaign_summary.loc[
    campaign_summary["Revenue"].idxmax()
]

col1, col2, col3 = st.columns(3)

col1.info(
    f"Highest Revenue Channel\n\n"
    f"**{best_revenue['Channel']}**\n\n"
    f"Revenue: ₹{best_revenue['Revenue']:,.0f}"
)

col2.success(
    f"Highest ROI Channel\n\n"
    f"**{best_roi['Channel']}**\n\n"
    f"ROI: {best_roi['ROI']:.2f}%"
)

col3.info(
    f"Top Revenue Campaign\n\n"
    f"**{best_campaign['Campaign']}**\n\n"
    f"Revenue: ₹{best_campaign['Revenue']:,.0f}"
)

# ==========================================
# AUTOMATED MARKETING RECOMMENDATIONS
# ==========================================

st.subheader("🤖 Automated Marketing Recommendations")

# Best and worst performing campaigns
best_campaign_roi = profitability.loc[
    profitability["ROI"].idxmax()
]

worst_campaign_roi = profitability.loc[
    profitability["ROI"].idxmin()
]

best_conversion = profitability.loc[
    profitability["Conversion_Rate"].idxmax()
]

st.success(
    f"🏆 Best Campaign: {best_campaign_roi['Campaign']} "
    f"has the highest ROI of {best_campaign_roi['ROI']:.2f}%."
)

st.warning(
    f"⚠️ Campaign Requiring Improvement: "
    f"{worst_campaign_roi['Campaign']} has the lowest ROI "
    f"of {worst_campaign_roi['ROI']:.2f}%."
)

st.info(
    f"📈 Best Conversion Rate: {best_conversion['Campaign']} "
    f"achieved a conversion rate of "
    f"{best_conversion['Conversion_Rate']:.2f}%."
)

# Generate recommendations
st.markdown("### Suggested Business Actions")

st.write(
    "1. Study the strategies used in the highest ROI campaign "
    "and consider applying them to future campaigns."
)

st.write(
    "2. Review the lowest ROI campaign and investigate "
    "its audience targeting and advertising costs."
)

st.write(
    "3. Analyze high-conversion campaigns to identify "
    "effective customer engagement strategies."
)

st.write(
    "4. Monitor cost per conversion to improve advertising "
    "budget allocation."
)

# ==========================================
# CAMPAIGN PERFORMANCE RANKING
# ==========================================

st.subheader("🏆 Campaign Performance Ranking")

ranking = profitability.sort_values(
    by="ROI",
    ascending=False
)

ranking_chart = px.bar(
    ranking,
    x="Campaign",
    y="ROI",
    color="ROI",
    color_continuous_scale="Tealgrn",
    text_auto=".2f",
    title="Campaigns Ranked by Return on Investment",
    template="plotly_white"
)

st.plotly_chart(
    ranking_chart,
    width="stretch"
)

st.caption(
    "Campaigns are ranked according to ROI, "
    "calculated using advertising expenditure."
)


# 13. DATA TABLE

st.subheader("📋 Campaign Data")

st.dataframe(filtered_data, width="stretch", hide_index=True)


# ==========================================
# 14. DOWNLOAD REPORT
# ==========================================

st.subheader("📥 Export Your Report")

csv_data = filtered_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Campaign Data",
    data=csv_data,
    file_name="marketing_performance_report.csv",
    mime="text/csv"
)

summary_csv = channel_summary.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Channel Performance Report",
    data=summary_csv,
    file_name="channel_performance_report.csv",
    mime="text/csv"
)


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.caption(
    "Marketing Performance Dashboard | "
    "Developed using Python, Pandas, Plotly and Streamlit."
)

st.caption(
    "Dataset contains simulated marketing campaign records "
    "for educational purposes."
)
