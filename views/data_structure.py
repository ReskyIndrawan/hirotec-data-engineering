import streamlit as st
import pandas as pd

# --- Data Structure Section ---
st.header("🧩 Data Structure Overview")

st.markdown(
    """
This section provides a detailed look into the structure and characteristics of the dataset used for the **Exhaust Production & Defect Analytics Dashboard**. The data covers a **5-year period** of manufacturing operations, including production quantities and comprehensive quality inspection results across two daily shifts.
"""
)

# Load data
try:
    df = pd.read_csv("./data/dummy_with_defects.csv")
    df["Date"] = pd.to_datetime(df["Date"])  # Ensure Date column is datetime

    # Calculate key metrics
    total_records = len(df)
    unique_products = df["ID Product"].nunique()
    start_date = df["Date"].min().strftime("%Y-%m-%d")
    end_date = df["Date"].max().strftime("%Y-%m-%d")
    num_years = df["Date"].dt.year.nunique()
    unique_shifts = df["Shift"].nunique()

    # Display key metrics using columns
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", f"{total_records:,}")
    with col2:
        st.metric("Unique Products", f"{unique_products:,}")
    with col3:
        st.metric("Data Span", f"{num_years} Years")
    with col4:
        st.metric("Shifts per Day", f"{unique_shifts}")

    st.info(f"Data covers from **{start_date}** to **{end_date}**.")

    st.markdown("### 📋 Column Descriptions")
    st.markdown(
        """
    The dataset is structured to capture all essential information regarding exhaust product manufacturing and quality control. Below is a detailed description of each column:

    | Column Name          | Data Type | Description                                                                 |
    |----------------------|-----------|-----------------------------------------------------------------------------|
    | **ID_Product**       | String    | Unique identifier for each manufactured exhaust product.                    |
    | **Date**             | Date      | The specific date of production (Monday to Friday, business days only).     |
    | **Shift**            | String    | Indicates the production shift: 'Day' or 'Night'.                           |
    | **Production_Qty**   | Integer   | Number of units produced during that specific shift.                        |
    | **Total_Daily_Production** | Integer | Total units produced on that particular day (sum of Day and Night shifts).  |
    | **Defect_Category**  | String    | Categorization of inspection results: 'No Defect', 'Leak', 'Dimensional', 'MicroCrack', or combinations like 'Leak+Dimensional', 'AllThree'. |
    | **Leak_Fail**        | Boolean   | `True` if the product failed the leak test; `False` otherwise.              |
    | **Dimension_Fail**   | Boolean   | `True` if the product failed the dimensional inspection; `False` otherwise. |
    | **MicroCrack_Fail**  | Boolean   | `True` if the product failed the micro crack detection; `False` otherwise.  |
    """
    )

    st.markdown("### 📊 Dataset Preview")
    st.dataframe(df.head(10), use_container_width=True)  # Display first 10 rows

    st.markdown("### 📈 Defect Category Distribution")
    defect_distribution = (
        df["Defect_Category"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
        .reset_index()
    )
    defect_distribution.columns = ["Defect Category", "Percentage (%)"]
    st.dataframe(defect_distribution, use_container_width=True)

    st.markdown("### 🔍 Data Quality Notes")
    st.markdown(
        """
    - **Completeness:** All critical columns are expected to be fully populated.
    - **Consistency:** Dates are in a consistent format, and shift names are standardized.
    - **Accuracy:** Production quantities and defect flags are recorded as per operational data.
    - **Representativeness:** The dataset provides a comprehensive view of 5 years of production and quality control.
    """
    )

except FileNotFoundError:
    st.error("❌ Error: 'dummy_with_defects.csv' not found in the 'data/' directory.")
    st.markdown(
        """
    Please ensure your file structure is as follows:
    ```
    your_streamlit_app/
    ├── app.py
    └── data/
        └── dummy_with_defects.csv
    ```
    """
    )
except Exception as e:
    st.error(f"An error occurred: {e}")
    st.markdown("Please check the CSV file for correct formatting and accessibility.")
