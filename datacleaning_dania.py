import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title='Data Cleaning Pro', page_icon='🧹', layout='wide')
st.title("🧹 Data Cleaning App")
st.write("Upload your data, clean it, and download the results!")

# a.) User can upload CSV or Excel
uploaded_file = st.file_uploader("Upload A CSV Or An Excel File", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Load data (using the logic we built before)
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Error: {e}")
        st.stop()

    # b.) Show missing values and duplicate records
    st.write("### 📊 Data Health Check")
    col1, col2 = st.columns(2)
    
    with col1:
        missing_count = df.isnull().sum().sum()
        st.metric("Total Missing Values", missing_count)
        if missing_count > 0:
            st.dataframe(df.isnull().sum()[df.isnull().sum() > 0], column_config={"value": "Missing Count"})

    with col2:
        duplicate_count = df.duplicated().sum()
        st.metric("Duplicate Records", duplicate_count)

    st.divider()
    st.write("### 🛠 Cleaning Actions")
    
    # We create columns for our buttons
    btn_col1, btn_col2, btn_col3 = st.columns(3)

    # c.) Button for removing missing values
    if btn_col1.button("🗑️ Remove Rows with Missing Values"):
        df = df.dropna()
        st.success("Dropped all rows with missing values!")

    # d.) Button for handling (filling) missing values
    if btn_col2.button("🩹 Fill Missing with 'Unknown' or 0"):
        # Fill text columns with "Unknown" and numeric with 0
        num_cols = df.select_dtypes(include=['number']).columns
        obj_cols = df.select_dtypes(include=['object']).columns
        df[num_cols] = df[num_cols].fillna(0)
        df[obj_cols] = df[obj_cols].fillna("Unknown")
        st.success("Filled missing values with defaults!")

    # e.) Button for removing duplicate values
    if btn_col3.button("👯 Remove Duplicate Records"):
        df = df.drop_duplicates()
        st.success(f"Removed duplicates! New shape: {df.shape}")

    st.divider()
    
    # f.) Provide a clean file for the user to see and download
    st.write("### ✨ Cleaned Data Preview")
    st.dataframe(df.head())

    # Create the download button
    # We convert the dataframe to CSV in memory so it can be downloaded
    csv_buffer = df.to_csv(index=False).encode('utf-8')
    
    st.download_button(
        label="📥 Download Cleaned Data as CSV",
        data=csv_buffer,
        file_name="cleaned_data.csv",
        mime="text/csv",
    )
