"""
Clean the raw hotel bookings data

Input : data/raw/hotel_bookings.csv
Output: data/processed/hotel_bookings_clean.csv
"""
import pandas as pd

# Load the file
raw = pd.read_csv(r"data/raw/hotel_bookings.csv")
data = raw.copy()

#--- Missing values ---

# Create flag column for agent, missing agent might signal that the booking was not made through an agent
data['agent_flag'] = data["agent"].notna().astype(int)

# Create flag column for company, missing company might signal if the payment for booking was made by company or the guest
data["company_flag"] = data['company'].notna().astype(int)

# Drop agent and company columns

data = data.drop(columns=["agent", "company"])

# Fill missing values in `country` with "Unknown"
data["country"] = data["country"].fillna("Unknown")

# Fill missing values in `children` with 0 and convert to integer
data["children"] = data["children"].fillna(0).astype(int)

# --- Impossible rows ---
# Zero guests: a booking with nobody staying cannot be real
zero_guests = data["adults"] + data["children"] + data["babies"] == 0

# Zero nights: revenue would be 0 and distort revenue-lost figures
zero_nights = data["stays_in_weekend_nights"] + data["stays_in_week_nights"] == 0

# Negative ADR: a negative room price is impossible
negative_adr = data["adr"] < 0

# Extreme ADR: one booking at 5400, over 10 times the next highest (510), likely a typo
extreme_adr = data["adr"] > 1000

# Undefined segment/channel: missing label, too few rows (5) to analyse
undefined_channel = (data["market_segment"] == "Undefined") | (data["distribution_channel"] == "Undefined")

# Keep only rows that fail none of the checks
data = data[~(zero_guests | zero_nights | negative_adr | extreme_adr | undefined_channel)]

# --- New columns ---

# total nights and guests per booking

data['total_nights'] = data['stays_in_weekend_nights'] + data['stays_in_week_nights']
data['total_guests'] = data['adults'] + data['children'] + data['babies']

# Booking revenue = adr * total nights
data['booking_revenue'] = data['total_nights'] * data['adr']

# Arrival date - Combine year, month, and day columns into a single datetime column

date_text = (
    data["arrival_date_year"].astype(str) + "-"
    + data["arrival_date_month"] + "-"
    + data["arrival_date_day_of_month"].astype(str)
)
data["arrival_date"] = pd.to_datetime(date_text, format="%Y-%B-%d")
# lead time bands - group days-before-arrival into 6 ranges

bins = [-1, 7, 30, 90, 180, 365, 10000]
labels = ["0-7 days", "8-30 days", "31-90 days", "91-180 days", "181-365 days", "365+ days"]

data["lead_time_band"] = pd.cut(data["lead_time"], bins=bins, labels=labels)

# --- Save cleaned data ---
data.to_csv("data/processed/hotel_bookings_clean.csv", index=False)
print("Saved:", data.shape)
