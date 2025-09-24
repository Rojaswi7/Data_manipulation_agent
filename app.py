import streamlit as st
import pandas as pd
from modules.data_upload import load_file, preview_data
from modules.data_cleaning import clean_missing, remove_duplicates
from modules.data_analysis import summary_stats, correlation_heatmap
from modules.visualization import plot_bar, plot_line, plot_pie
from modules.ai_insights import generate_insights
from modules.export_reports import export_pdf, export_powerbi

st.title("Data Cleaning & Visualization AI Agent v1")

uploaded_file = st.file_uploader("Upload CSV or Excel file", type=['csv', 'xls', 'xlsx'])

if uploaded_file:
    df = load_file(uploaded_file)
    st.subheader("Preview Data")
    st.dataframe(preview_data(df))

    # --- Cleaning Section ---
    if st.button("Clean Data"):
        df = clean_missing(df)
        df = remove_duplicates(df)
        st.success("Data Cleaned Successfully!")
        st.dataframe(df.head())

    # --- Analysis Section ---
    if st.checkbox("Show Summary Stats"):
        st.write(summary_stats(df))

    if st.checkbox("Show Correlation Heatmap"):
        correlation_heatmap(df)

    # --- Interactive Visualization Section ---
    st.subheader("Interactive Visualizations")
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()

    chart_type = st.selectbox("Select Chart Type", ["Bar", "Line", "Pie"])
    if chart_type in ["Bar", "Line"]:
        x_col = st.selectbox("X-axis", cat_cols + numeric_cols)
        y_col = st.selectbox("Y-axis", numeric_cols)
        if st.button("Generate Chart"):
            if chart_type == "Bar":
                plot_bar(df, x_col, y_col)
            elif chart_type == "Line":
                plot_line(df, x_col, y_col)
    elif chart_type == "Pie":
        names_col = st.selectbox("Names Column", cat_cols + numeric_cols)
        values_col = st.selectbox("Values Column", numeric_cols)
        if st.button("Generate Pie Chart"):
            plot_pie(df, names_col, values_col)

    # --- AI Insights ---
    if st.checkbox("Generate AI Insights"):
        insights = generate_insights(df)
        st.subheader("AI Insights")
        st.write(insights)
    else:
        insights = "No AI insights generated"

    # --- Export Section ---
    st.subheader("Export Reports")
    if st.button("Export PDF Report"):
        pdf_file = export_pdf(df, insights)
        st.success(f"PDF report generated: {pdf_file}")

    if st.button("Export PowerBI-ready Excel"):
        excel_file = export_powerbi(df)
        st.success(f"PowerBI-ready Excel generated: {excel_file}")
