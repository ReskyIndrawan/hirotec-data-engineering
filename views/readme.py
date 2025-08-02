import streamlit as st

st.markdown(
    """
# 🏭 Exhaust Production & Defect Analytics Dashboard

## Project Overview

This dashboard was developed to **record and analyze the production and inspection results of exhaust products** over a 5-year period. The dataset captures daily production data, including both **Day and Night shifts**, and inspection outcomes for three critical quality parameters: **Leak Test**, **Dimensional Inspection**, and **Micro Crack Detection**.

---

## 🎯 Project Objectives

- **Track total exhaust production** over 5 years, split by shift (Day/Night) and date.
- **Monitor inspection results** for each product, identifying which units failed due to leak, dimensional, or micro crack issues.
- **Quantify defect rates** for each failure mode and their combinations, using joint probability analysis.
- **Visualize trends and patterns** in production and defect rates over time.
- **Support management decisions** with actionable insights and recommendations for process improvement.

---

## 🧩 Data Structure

- **ID_Product**: Unique identifier for each exhaust product.
- **Date**: Production date (Monday–Friday, business days only).
- **Shift**: 'Day' or 'Night' shift.
- **Production_Qty**: Number of units produced per shift.
- **Total_Daily_Production**: Total units produced per day (sum of both shifts).
- **Defect_Category**: Inspection result category (e.g., 'Leak', 'Dimensional', 'MicroCrack', combinations, or 'No Defect').
- **Leak_Fail**: Boolean, True if failed leak test.
- **Dimension_Fail**: Boolean, True if failed dimensional inspection.
- **MicroCrack_Fail**: Boolean, True if failed micro crack detection.

---

## 📊 Key Analyses Enabled

- **Defect Rate Calculation**:  
  Calculate the percentage of products failing each inspection type (leak, dimensional, micro crack) and their combinations.
- **Shift-Based Analysis**:  
  Compare defect rates and production output between Day and Night shifts to identify operational patterns or issues.
- **Trend Visualization**:  
  Visualize monthly or yearly trends in production and defect rates to spot recurring problems or improvements.
- **Joint Probability Analysis**:  
  Assess the likelihood and frequency of combined defects (e.g., Leak + Dimensional, Leak + MicroCrack, All Three) to prioritize root cause investigations.
- **Management Recommendations**:  
  - If a particular defect type or combination is increasing, recommend targeted process improvements, staff training, or equipment maintenance.
  - If defect rates are consistently low, highlight best practices and encourage their continuation.
  - Use shift-based insights to optimize scheduling or resource allocation.

---

## 💡 Additional Insights

- **Root Cause Prioritization**:  
  By identifying which defect combinations are most frequent, management can focus on the most impactful process improvements.
- **Continuous Improvement**:  
  Regularly reviewing this dashboard helps ensure quality standards are maintained and improved over time.
- **Predictive Maintenance**:  
  If certain defects spike after specific intervals, consider implementing predictive maintenance for relevant equipment.

---

## 🚦 How to Use

1. **Explore production and defect trends** using the interactive charts and filters.
2. **Drill down by shift, date, or defect type** to identify specific issues.
3. **Download filtered data** for further analysis or reporting.
4. **Review management recommendations** and take action based on data-driven insights.

"""
)
