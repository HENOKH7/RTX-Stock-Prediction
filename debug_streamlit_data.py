"""
Debug streamlit cache/data loading issue
Creates a minimal streamlit app to replicate exact dashboard behavior
"""

import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime
import sys

# === COPY EXACT load_data function from dashboard ===
def load_data(start_date=None, source="Yahoo Finance", csv_file=None, end_date=None):
    """EXACT function from dashboard"""
    start_date_str = str(start_date) if start_date else "1962-01-01"
    
    if source == "Local CSV" and csv_file:
        try:
            df = pd.read_csv(csv_file, index_col=0, parse_dates=True)
            if 'Date' in df.columns:
                df = pd.read_csv(csv_file, parse_dates=['Date'])
                df.set_index('Date', inplace=True)
            
            required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
            if start_date:
                df = df[df.index >= start_date]
            if end_date:
                df = df[df.index <= pd.to_datetime(end_date)]
            
            df = df[required_cols]
            df = df.ffill().bfill()
            return df
        except Exception as e:
            st.error(f"[X] Error loading CSV: {e}")
            return None
    else:
        # Yahoo Finance
        start_date_str = start_date if start_date else "1962-01-01"
        end_dt = pd.to_datetime(end_date) if end_date else datetime.now()
        end_label = str(end_date) if end_date else "now (real-time)"
        
        print(f"[DEBUG] Calling yf.download with: start={start_date_str}, end={end_dt}, end_type={type(end_dt)}")
        
        df = yf.download("RTX", start=start_date_str, end=end_dt, progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.ffill().bfill()
        
        print(f"[DEBUG] YF returned data from {df.index[0].date()} to {df.index[-1].date()}, {len(df)} rows")
        return df


st.set_page_config(page_title="Debug MAPE 1.25", layout="wide")
st.title("Debug Dashboard Data Loading Issue")

col1, col2 = st.columns(2)

with col1:
    st.header("Test 1: YF with freeze end='2026-01-15'")
    
    freeze_end_date = datetime(2026, 1, 15).date()
    freeze_date_str = freeze_end_date.strftime('%Y-%m-%d')
    
    st.info(f"Freeze date object: {freeze_end_date}")
    st.info(f"Formatted string: {freeze_date_str}")
    st.info(f"pd.to_datetime result: {pd.to_datetime(freeze_date_str)}")
    
    df1 = load_data(start_date="1962-01-01", source="Yahoo Finance", end_date=freeze_date_str)
    if df1 is not None:
        st.success(f"Data loaded: {df1.index[0].date()} to {df1.index[-1].date()}")
        st.info(f"Total records: {len(df1)}")
        st.dataframe(df1.tail(5))

with col2:
    st.header("Test 2: YF with end parameter as date object")
    
    # Try passing date object directly
    try:
        end_dt = pd.to_datetime(freeze_end_date)
        print(f"[DEBUG] Calling yf.download directly with date object: {end_dt}, type={type(end_dt)}")
        
        df2 = yf.download("RTX", start="1962-01-01", end=end_dt, progress=False)
        if isinstance(df2.columns, pd.MultiIndex):
            df2.columns = df2.columns.get_level_values(0)
        df2 = df2.ffill().bfill()
        
        st.success(f"Data loaded: {df2.index[0].date()} to {df2.index[-1].date()}")
        st.info(f"Total records: {len(df2)}")
        st.dataframe(df2.tail(5))
    except Exception as e:
        st.error(f"Error: {e}")

st.markdown("---")

st.header("Manual Test with Different End Dates")

end_dates_to_test = [
    ("2026-01-14", "One day before freeze"),
    ("2026-01-15", "Freeze date (exclusive)"),
    ("2026-01-16", "One day after freeze"),
]

for end_str, label in end_dates_to_test:
    st.subheader(f"{label}: end='{end_str}'")
    
    df_test = load_data(start_date="2026-01-01", source="Yahoo Finance", end_date=end_str)
    if df_test is not None:
        st.write(f"Data from {df_test.index[0].date()} to {df_test.index[-1].date()}, {len(df_test)} rows")
        st.dataframe(df_test)
    else:
        st.error("Failed to load data")
