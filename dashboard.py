import streamlit as st
import pandas as pd
import numpy as np
from data_manager import DataManager
from visualization import create_hist_plot, create_scatter_plot, create_correlation_heatmap

st.set_page_config(page_title="Dataset Analytica", layout="wide")
st.title("🤖 Dataset Analytica")

# Initialize DataManager
@st.cache_resource
def get_handler():
    return DataManager()

handler = get_handler()

# Session State Setup
if 'df' not in st.session_state: st.session_state['df'] = None
if 'dataset_options' not in st.session_state: st.session_state['dataset_options'] = {}

# --- SIDEBAR ---
st.sidebar.header("1. Data Source")
data_source = st.sidebar.radio("Select Source:", ["Upload CSV", "Smart Search (Kaggle)"])

if data_source == "Upload CSV":
    uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])
    if uploaded_file:
        st.session_state['df'] = pd.read_csv(uploaded_file)
        st.sidebar.success("✅ File Uploaded!")

elif data_source == "Smart Search (Kaggle)":
    search_query = st.sidebar.text_input("Enter Topic", "Iris")
    if st.sidebar.button("🔎 Search New Data"):
        st.session_state['dataset_options'] = handler.search_kaggle(search_query)
        st.session_state['df'] = None
        st.rerun()

    if st.session_state['dataset_options']:
        selected_title = st.sidebar.selectbox("Select Dataset:", list(st.session_state['dataset_options'].keys()))
        if st.sidebar.button("⬇️ Download & Load"):
            st.session_state['df'] = handler.download_dataset(st.session_state['dataset_options'][selected_title])
            st.rerun()

# --- MAIN DISPLAY ---
if st.session_state['df'] is not None:
    df = st.session_state['df']
    st.subheader(f"📊 Active Dataset: {df.shape[0]} Rows, {df.shape[1]} Columns")
    
    # Stats
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Rows", df.shape[0])
    c2.metric("Missing Values", df.isnull().sum().sum())
    c3.metric("Columns", df.shape[1])

    tab1, tab2, tab3 = st.tabs(["📄 Data Preview", "📈 Summary Statistics", "🎨 Data Visualization"])
    
    with tab1:
        st.dataframe(df, height=300)
        # Clean & Download
        c_btn1, c_btn2 = st.columns(2)
        with c_btn1:
            if st.button("🚀 Auto-Clean Data"):
                st.session_state['df'] = handler.clean_data(df)
                st.success("✨ Data Cleaned!")
                st.rerun()
        with c_btn2:
            st.download_button("📥 Download Final CSV", df.to_csv(index=False).encode('utf-8'), "cleaned_data.csv")

    with tab2:
        st.write("### Numerical Summary")
        st.dataframe(df.describe())
        st.write("### Categorical Summary")
        cat_df = df.select_dtypes(include='object')
        if not cat_df.empty:
            st.dataframe(cat_df.describe())
        else:
            st.info("No categorical columns found.")

    with tab3:
        st.write("### Visualizations")
        plot_type = st.radio("Select Plot Type:", ["Histogram", "Scatter Plot", "Correlation Heatmap"], horizontal=True)
        
        num_cols = df.select_dtypes(include=np.number).columns.tolist()
        
        if plot_type == "Histogram":
            if len(num_cols) > 0:
                col = st.selectbox("Select Column to Plot:", num_cols)
                st.pyplot(create_hist_plot(df, col))
            else:
                st.warning("No numeric columns available for histogram.")
                
        elif plot_type == "Scatter Plot":
            if len(num_cols) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    x_col = st.selectbox("Select X-axis:", num_cols, index=0)
                with col2:
                    y_col = st.selectbox("Select Y-axis:", num_cols, index=1)
                st.pyplot(create_scatter_plot(df, x_col, y_col))
            else:
                st.warning("Need at least 2 numeric columns for a scatter plot.")
                
        elif plot_type == "Correlation Heatmap":
            if len(num_cols) >= 2:
                st.pyplot(create_correlation_heatmap(df))
            else:
                st.warning("Need at least 2 numeric columns for correlation heatmap.")
