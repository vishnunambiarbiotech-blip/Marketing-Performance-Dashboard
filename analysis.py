
import pandas as pd

# Read the dataset
data = pd.read_csv("Dataset/marketing_data.csv")

print("ORIGINAL DATASET")
print(data.head())

# Check missing values
print("\nMISSING VALUES")
print(data.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

# Check data types
print("\nDATA TYPES")
print(data.dtypes)

# Remove missing values
data = data.dropna()

# Remove duplicate records
data = data.drop_duplicates()

# Convert Date column into date format
data["Date"] = pd.to_datetime(data["Date"])

print("\nCLEANED DATASET")
print(data.head())

print("\nTOTAL RECORDS AFTER CLEANING:", len(data))


# MARKETING KPI CALCULATIONS

# Click Through Rate
data["CTR"] = (data["Clicks"] / data["Impressions"]) * 100

# Conversion Rate
data["Conversion_Rate"] = (data["Conversions"] / data["Clicks"]) * 100

# Return on Investment
data["ROI"] = ((data["Revenue"] - data["Ad_Spend"]) / data["Ad_Spend"]) * 100

# Cost Per Conversion
data["Cost_Per_Conversion"] = data["Ad_Spend"] / data["Conversions"]

# Display calculated KPIs
print("\nMARKETING KPI ANALYSIS")

print(data[["Campaign", "Channel", "CTR", "Conversion_Rate", "ROI", "Cost_Per_Conversion"]])


# CHANNEL-WISE PERFORMANCE ANALYSIS

channel_data = data.groupby("Channel").agg({
    "Impressions": "sum",
    "Clicks": "sum",
    "Conversions": "sum",
    "Ad_Spend": "sum",
    "Revenue": "sum"
}).reset_index()

# Calculate overall channel KPIs
channel_data["CTR"] = (
    channel_data["Clicks"] / channel_data["Impressions"]
) * 100

channel_data["Conversion_Rate"] = (
    channel_data["Conversions"] / channel_data["Clicks"]
) * 100

channel_data["ROI"] = (
    (channel_data["Revenue"] - channel_data["Ad_Spend"])
    / channel_data["Ad_Spend"]
) * 100

channel_data["Cost_Per_Conversion"] = (
    channel_data["Ad_Spend"] / channel_data["Conversions"]
)

print("\nCHANNEL-WISE PERFORMANCE")
print(channel_data.round(2).to_string(index=False))

# Identify the best-performing channels
print("\nBEST PERFORMING CHANNELS")

print("Highest Revenue:",
      channel_data.loc[channel_data["Revenue"].idxmax(), "Channel"])

print("Highest ROI:",
      channel_data.loc[channel_data["ROI"].idxmax(), "Channel"])

print("Highest Conversions:",
      channel_data.loc[channel_data["Conversions"].idxmax(), "Channel"])


# SAVE ANALYSIS RESULTS

data.to_csv("Dataset/cleaned_marketing_data.csv", index=False)

channel_data.to_csv("Dataset/channel_performance.csv", index=False)

print("\nAnalysis results saved successfully!")




