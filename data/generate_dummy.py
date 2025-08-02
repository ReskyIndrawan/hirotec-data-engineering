import pandas as pd
import numpy as np
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate data spesification
total_rows = 2600  # Assumtion data for 5 years in 2 shift schedule
star_year = 2019  # Starting data from 2019-01-01
num_years = 5  # Making boundry data for 5 years only
days_per_yr = 260  # Assumtion work days for 5 years

# Calculate actual working days needed (since we have 2 shifts per daya)
actual_work_days = total_rows // 2  # 1300 working days for 5 year

# Generate Exhaust Product IDs
id_product = [f"EX_{i:003d}" for i in range(1, total_rows + 1)]

# Generate working dates (business days only)
dates = []
for year in range(star_year, star_year + num_years):
    # Generate business days for each year
    biz_days = pd.bdate_range(start=f"{year}-01-01", end=f"{year}-12-31", freq="B")
    dates.extend(biz_days)

# Take only the required number of working days
dates = dates[:actual_work_days]

# Create dates for both shifts (each date appears twice)
all_dates = []
all_shifts = []

for date in dates:
    # Add day shift
    all_dates.append(date)
    all_shifts.append("Day")

    # Add Night shift
    all_dates.append(date)
    all_shifts.append("Night")

# Generate production order
order_list = [320, 280, 260]
day_production = np.random.choice(
    order_list, size=total_rows // 2
)  # Day shift production
night_production = np.random.choice(
    order_list, size=total_rows // 2
)  # Night shift production

# Combine production data (alternate between day and night)
production_qty = []
for i in range(total_rows // 2):
    production_qty.append(day_production[i])  # Day shift
    production_qty.append(night_production[i])  # Night shift

# Calculate total production per day
total_production = []
for i in range(total_rows // 2):
    daily_total = day_production[i] + night_production[i]
    total_production.append(daily_total)  # Day shift gets the total
    total_production.append(daily_total)  # Night shift gets the same total


df = pd.DataFrame(
    {
        "ID Product": id_product,
        "Date": all_dates,
        "Shift": all_shifts,
        "Production_Qty": production_qty,
        "Total_daily_Production": total_production,
    }
)

df.to_csv("data/dummy.csv", index=False)
