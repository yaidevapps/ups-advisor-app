# utils/data_loader.py

import pandas as pd
import streamlit as st
from pathlib import Path

@st.cache_data
def load_course_data():
    """
    Loads and preprocesses the course data from the CSV file.
    This version creates a single, reliable 'Units' column to handle
    inconsistencies in the source data.
    """
    data_file_path = Path("./data/courses-report.2025-09-08.csv")
    
    if not data_file_path.exists():
        st.error(f"Error: The data file was not found at {data_file_path}")
        return None
        
    try:
        df = pd.read_csv(data_file_path)
        
        # --- THE DEFINITIVE FIX IS HERE ---
        # 1. Convert both potential unit columns to numeric, filling errors with 0.
        value_units = pd.to_numeric(df["Units - Units - Value"], errors='coerce').fillna(0)
        min_units = pd.to_numeric(df["Units - Units - Min Units"], errors='coerce').fillna(0)
        
        # 2. Create a new, reliable 'Units' column.
        #    Use the 'Value' column if it's greater than 0, otherwise use the 'Min Units' column.
        df['Units'] = value_units.where(value_units > 0, min_units)
        
        return df
        
    except Exception as e:
        st.error(f"An error occurred while loading the course data: {e}")
        return None