import streamlit as st
import pandas as pd
import plotly.express as px

st.header("📈 Exhaust Production & Defect Analytics")

# Load data
df = pd.read_csv("./data/dummy_with_defects.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.strftime("%b")
df["MonthNum"] = df["Date"].dt.month
df = df.sort_values(["Year", "MonthNum", "Date"])

# Sidebar filter
with st.sidebar:
    st.subheader("🔎 Filter Data")
    years = sorted(df["Year"].unique())
    selected_year = st.selectbox("Select Year", ["All"] + [str(y) for y in years])
    months = list(df["Month"].unique())
    selected_month = st.selectbox("Select Month", ["All"] + months)
    shifts = sorted(df["Shift"].unique())
    selected_shift = st.selectbox("Select Shift", ["All"] + shifts)
    defect_cats = ["All"] + sorted(df["Defect_Category"].unique())
    selected_defect = st.selectbox("Select Defect Category", defect_cats)
    chart_type = st.radio("Chart Type", ["Bar", "Line", "Pie"])

# Filter data
filtered_df = df.copy()
if selected_year != "All":
    filtered_df = filtered_df[filtered_df["Year"] == int(selected_year)]
if selected_month != "All":
    filtered_df = filtered_df[filtered_df["Month"] == selected_month]
if selected_shift != "All":
    filtered_df = filtered_df[filtered_df["Shift"] == selected_shift]
if selected_defect != "All":
    filtered_df = filtered_df[filtered_df["Defect_Category"] == selected_defect]

# --- Analytics Table ---
st.markdown("### 📋 Defect Category Summary")
summary = (
    filtered_df["Defect_Category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .reset_index()
)
summary.columns = ["Defect Category", "Percentage (%)"]
st.dataframe(summary, use_container_width=True)

# --- Visualization ---
st.markdown("### 📊 Visualization")
if chart_type == "Bar":
    bar_data = (
        filtered_df.groupby(["Defect_Category", "Shift"])
        .size()
        .reset_index(name="Count")
    )
    fig = px.bar(
        bar_data,
        x="Defect_Category",
        y="Count",
        color="Shift",
        barmode="group",
        title="Defect Count by Category and Shift",
    )
elif chart_type == "Line":
    # Trend per month
    trend = (
        filtered_df.groupby(["Year", "Month", "Defect_Category"])
        .size()
        .reset_index(name="Count")
    )
    fig = px.line(
        trend,
        x="Month",
        y="Count",
        color="Defect_Category",
        line_group="Year",
        markers=True,
        title="Monthly Defect Trend",
    )
elif chart_type == "Pie":
    pie_data = filtered_df["Defect_Category"].value_counts().reset_index()
    pie_data.columns = ["Defect Category", "Count"]
    fig = px.pie(
        pie_data,
        names="Defect Category",
        values="Count",
        title="Defect Category Distribution",
    )
else:
    fig = px.bar()

st.plotly_chart(fig, use_container_width=True)

# --- Shift Analysis ---
st.markdown("### 🌓 Shift-based Defect Rate")
shift_defect = (
    filtered_df.groupby(["Shift", "Defect_Category"]).size().reset_index(name="Count")
)
st.dataframe(shift_defect, use_container_width=True)

# --- Insight & Recommendations ---
st.markdown("### 💡 Insights & Recommendations")
most_fail = summary[summary["Defect Category"] != "No Defect"].sort_values(
    "Percentage (%)", ascending=False
)
if not most_fail.empty:
    top_defect = most_fail.iloc[0]["Defect Category"]
    top_pct = most_fail.iloc[0]["Percentage (%)"]
    st.error(f"🚨 The most frequent defect is **{top_defect}** ({top_pct}%).")
    st.markdown(
        f"""
    - **Action:** Investigate root causes for {top_defect}. Review process, materials, and operator training.
    - **If trend is increasing:** Consider equipment maintenance, supplier evaluation, or process improvement.
    """
    )
else:
    st.success(
        "✅ No significant defects detected. Maintain current quality controls and best practices."
    )

# --- Joint Probability & Combination Analysis ---
st.markdown("### 🔗 Defect Combination Analysis")
combo_cats = [
    "Leak+Dimensional",
    "Leak+MicroCrack",
    "Dimensional+MicroCrack",
    "AllThree",
]
combo_df = filtered_df[filtered_df["Defect_Category"].isin(combo_cats)]
combo_summary = (
    combo_df["Defect_Category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .reset_index()
)
combo_summary.columns = ["Defect Combination", "Percentage (%)"]
st.dataframe(combo_summary, use_container_width=True)
if not combo_summary.empty:
    st.warning(
        "⚠️ Combination defects detected. Prioritize root cause analysis for these cases, as they may indicate systemic issues."
    )

# --- Download filtered data ---
csv = filtered_df.to_csv(index=False)
st.download_button(
    label="📥 Download Filtered Data as CSV",
    data=csv,
    file_name="filtered_exhaust_analytics.csv",
    mime="text/csv",
)
