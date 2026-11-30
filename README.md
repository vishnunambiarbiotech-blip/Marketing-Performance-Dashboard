
# Marketing Performance Dashboard

An interactive marketing analytics dashboard developed using Python and Streamlit to evaluate marketing campaign performance, analyse marketing channels, and generate data-driven recommendations.

## Project Overview

The Marketing Performance Dashboard helps users understand how effectively marketing campaigns are performing through key performance indicators (KPIs), visual analytics, and campaign comparisons.

The dashboard provides an interactive way to analyse marketing data and identify opportunities to improve campaign performance.

## Key Features

- **Key Performance Indicators:** Displays impressions, clicks, conversions, revenue, click-through rate (CTR), conversion rate, and return on investment (ROI).
- **Channel Analysis:** Compares the performance of different marketing channels.
- **Campaign Analysis:** Evaluates campaign profitability and ROI.
- **Conversion Funnel:** Visualises the progression from impressions to clicks and conversions.
- **Revenue Trends:** Displays revenue patterns over time.
- **Automated Recommendations:** Generates rule-based suggestions using campaign performance metrics.
- **Interactive Dashboard:** Allows users to explore results through visualisations and filters.

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## Project Structure

```text
Marketing-Performance-Dashboard/
│
├── app.py
├── analysis.py
├── requirements.txt
├── README.md
│
├── Dataset/
│   ├── marketing_data.csv
│   ├── cleaned_marketing_data.csv
│   └── channel_performance.csv
│
└── Screenshots/
    ├── dashboard_overview.png
    ├── channel_analysis.png
    ├── campaign_profitability.png
    └── recommendations.png
```

*Note: Update the dataset and screenshot filenames in this structure if your actual filenames are different.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Marketing-Performance-Dashboard
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```bash
.venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your default web browser.

## Analysis and Insights

The project analyses marketing performance across different campaigns and channels using metrics such as:

- Click-through rate (CTR)
- Conversion rate
- Cost per conversion
- Revenue
- Return on investment (ROI)

The results help identify high-performing campaigns, compare marketing channels, and highlight areas that may require improvement.

## Limitations

- The dashboard uses the available project dataset.
- Recommendations are generated using predefined, rule-based conditions.
- The dashboard does not currently use machine learning or real-time data integration.

## Future Scope

- Integration with live marketing platforms and APIs.
- Predictive analytics using machine learning.
- Advanced customer segmentation.
- Automated campaign optimisation.
- Real-time performance monitoring.

## Author

Vishnu Nambiar

## Project

Marketing Performance Dashboard
