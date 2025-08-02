# 🚗 Exhaust Production & Defect Analytics Dashboard

This repository contains a Streamlit dashboard and dummy dataset for simulating and analyzing exhaust product manufacturing and quality inspection data.  
The project is designed to help visualize production trends, monitor defect rates, and provide actionable insights for process improvement in a manufacturing environment.

---

## 🎯 Project Objectives

- **Production Monitoring:** Track daily and shift-based production volumes over multiple years.
- **Defect Analysis:** Identify and analyze the frequency and types of defects (leak, dimensional, microcrack, and their combinations).
- **Process Optimization:** Provide management with data-driven recommendations to reduce defects and improve quality.
- **Quality Control:** Enable root cause analysis by correlating defect types with production shifts, dates, and other parameters.

---

## 📦 Data Structure

The `dummy_with_defects.csv` dataset simulates 5 years of production and inspection data.  
Each row represents a production batch for a specific shift and date.

| Column Name              | Data Type | Description                                                                                                                  |
| ------------------------ | --------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `ID_Product`             | String    | Unique identifier for each manufactured exhaust product.                                                                     |
| `Date`                   | Date      | Production date (YYYY-MM-DD), only working days (Mon–Fri).                                                                   |
| `Shift`                  | String    | Production shift: 'Day' or 'Night'.                                                                                          |
| `Production_Qty`         | Integer   | Number of units produced during the shift.                                                                                   |
| `Total_daily_Production` | Integer   | Total units produced on that day (sum of both shifts).                                                                       |
| `Defect_Category`        | String    | Inspection result: 'No Defect', 'Leak', 'Dimensional', 'MicroCrack', or combinations (e.g., 'Leak+Dimensional', 'AllThree'). |
| `Leak_Fail`              | Boolean   | `True` if the product failed the leak test; `False` otherwise.                                                               |
| `Dimension_Fail`         | Boolean   | `True` if the product failed the dimensional inspection; `False` otherwise.                                                  |
| `MicroCrack_Fail`        | Boolean   | `True` if the product failed the micro crack detection; `False` otherwise.                                                   |

---

## ⚙️ Key Features

- **Interactive Filters:** Filter data by year, month, shift, and defect category.
- **Visualizations:**
  - Bar chart: Defect count by category and shift.
  - Line chart: Monthly defect trends.
  - Pie chart: Defect category distribution.
- **Defect Combination Analysis:** Identify and monitor batches with multiple simultaneous defects.
- **Shift Analysis:** Compare defect rates between day and night shifts.
- **Automated Insights:** Dashboard provides management recommendations based on defect trends.
- **Data Export:** Download filtered data for further analysis.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- `pip` (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ReskyIndrawan/hirotec-data-engineering
   ```
2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   _(See "Generating `requirements.txt`" below.)_

### Generating Dummy Data

If you want to regenerate the dummy data, use the provided script (e.g., `generate_dummy_data.py`):

```bash
python generate_dummy_data.py
```
