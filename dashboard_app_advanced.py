# -*- coding: utf-8 -*-
"""
RTX STOCK PREDICTION - ADVANCED DASHBOARD (Percentage Change Approach)
Dashboard XGBoost RTX Stock Prediction — 43 Fitur Teknikal, Split 85:15, dengan opsi Freeze Data
"""

# Fix for Windows multiprocessing/threading issue with sklearn/joblib
import sys
import os
if sys.platform == 'win32':
    import multiprocessing
    multiprocessing.freeze_support()
    if __name__ != '__main__':
        __name__ = '__main__'

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, r2_score, mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator

# NewsAPI untuk berita real-time
try:
    from newsapi import NewsApiClient
    NEWSAPI_AVAILABLE = True
except ImportError as e:
    NEWSAPI_AVAILABLE = False
except Exception as e:
    NEWSAPI_AVAILABLE = False


def get_newsapi_key() -> str | None:
    """Ambil API key NewsAPI dari Streamlit secrets atau environment variable.

    Prioritas:
    1) st.secrets["NEWSAPI_KEY"]
    2) env var: NEWSAPI_KEY / NEWS_API_KEY
    """

    key: str | None = None
    try:
        # st.secrets akan tersedia jika user membuat .streamlit/secrets.toml
        key = st.secrets.get("NEWSAPI_KEY")
    except Exception:
        key = None

    if not key:
        key = os.environ.get("NEWSAPI_KEY") or os.environ.get("NEWS_API_KEY")

    if not key:
        return None

    key = str(key).strip()
    return key or None


def classify_newsapi_error(err: Exception | str) -> tuple[str, str]:
    """Klasifikasi error NewsAPI agar UI bisa menampilkan diagnosis yang akurat."""
    text = str(err)
    low = text.lower()

    if (
        "nameresolutionerror" in low
        or "failed to resolve" in low
        or "getaddrinfo failed" in low
        or "temporary failure in name resolution" in low
        or "nodename nor servname" in low
    ):
        return "dns_error", "DNS gagal resolve host newsapi.org"

    if "timeout" in low or "timed out" in low:
        return "timeout", "Koneksi ke NewsAPI timeout"

    if "apikeyinvalid" in low or "api key" in low or "api_key" in low or "401" in low:
        return "auth_error", "API key NewsAPI tidak valid atau tidak aktif"

    if "ratelimited" in low or "rate limit" in low or "429" in low:
        return "rate_limit", "Rate limit / quota NewsAPI tercapai"

    if "parameterinvalid" in low:
        return "parameter_error", "Parameter request NewsAPI tidak valid"

    if "connection" in low or "connectionpool" in low or "max retries exceeded" in low:
        return "network_error", "Koneksi ke NewsAPI gagal"

    return "unknown_error", "Error NewsAPI tidak terklasifikasi"

import html

# Page config
st.set_page_config(
    page_title="RTX Advanced Dashboard",
    page_icon="chart_with_upwards_trend",
    layout="wide"
)

# Custom CSS - FUTURISTIC DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');

.main {
    padding: 0rem 1rem;
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(255, 255, 255, 0.05);
    padding: 10px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
}

.stTabs [data-baseweb="tab"] {
    height: 50px;
    background: linear-gradient(135deg, rgba(102, 126, 234, 0.3), rgba(118, 75, 162, 0.3));
    border-radius: 10px;
    color: white;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 700;
    border: 1px solid rgba(255, 255, 255, 0.1);
    transition: all 0.3s ease;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #667eea, #764ba2);
    box-shadow: 0 0 20px rgba(102, 126, 234, 0.5);
    border: 1px solid rgba(255, 255, 255, 0.3);
}

.metric-card {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
    backdrop-filter: blur(10px);
    border-radius: 15px;
    padding: 20px;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 48px rgba(102, 126, 234, 0.4);
}

.neon-text {
    font-family: 'Orbitron', sans-serif;
    text-shadow: 0 0 10px rgba(102, 126, 234, 0.8),
                 0 0 20px rgba(102, 126, 234, 0.6),
                 0 0 30px rgba(102, 126, 234, 0.4);
}

.glowing-border {
    border: 2px solid rgba(102, 126, 234, 0.5);
    box-shadow: 0 0 15px rgba(102, 126, 234, 0.3),
                inset 0 0 15px rgba(102, 126, 234, 0.1);
    animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
    from {
        box-shadow: 0 0 15px rgba(102, 126, 234, 0.3),
                    inset 0 0 15px rgba(102, 126, 234, 0.1);
    }
    to {
        box-shadow: 0 0 25px rgba(102, 126, 234, 0.6),
                    inset 0 0 25px rgba(102, 126, 234, 0.2);
    }
}

.prediction-badge {
    display: inline-block;
    padding: 5px 15px;
    border-radius: 20px;
    font-family: 'Rajdhani', sans-serif;
    font-weight: 700;
    font-size: 14px;
    letter-spacing: 1px;
}

.stMetric {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
    backdrop-filter: blur(10px);
    padding: 15px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

/* Futuristic scrollbar */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.05);
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #667eea, #764ba2);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, #764ba2, #667eea);
}

/* Card animations */
@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.animated-card {
    animation: slideIn 0.5s ease-out;
}

/* Text colors */
h1, h2, h3, h4, h5, h6, p, span, div, label {
    color: rgba(255, 255, 255, 0.95) !important;
}

.stMarkdown {
    color: rgba(255, 255, 255, 0.9);
}
</style>
""", unsafe_allow_html=True)


# ========== DATA & FEATURES ==========

@st.cache_data(ttl=3600, show_spinner="Loading data...")
def load_data(start_date=None, source="Yahoo Finance", csv_file=None, end_date=None):
    """Load RTX data with customizable start date, source, and optional freeze end date.
    
    Cache key includes start_date and end_date to ensure different date ranges are cached separately.
    If end_date is provided, data will be limited to that date (freeze mode).
    """
    # Default start: RTX IPO date (covers full historical data)
    start_date_str = str(start_date) if start_date else "1962-01-01"
    
    if source == "Local CSV" and csv_file:
        try:
            # Try reading CSV with different configurations
            try:
                # First try: Tanggal as index
                df = pd.read_csv(csv_file, index_col=0, parse_dates=True)
            except:
                # Second try: Tanggal as regular column
                df = pd.read_csv(csv_file, parse_dates=['Tanggal'])
                if 'Tanggal' in df.columns:
                    df.set_index('Tanggal', inplace=True)
            
            # Ensure required columns exist
            required_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
            missing_cols = [col for col in required_cols if col not in df.columns]
            
            if missing_cols:
                st.error(f"[ERROR] CSV kehilangan kolom yang diperlukan: {missing_cols}")
                st.info(f"[INFO] Kolom yang ditemukan: {list(df.columns)}")
                return None
            
            # Filter by start_date if provided
            if start_date:
                df = df[df.index >= start_date]
            
            # Filter by end_date if provided (freeze mode)
            if end_date:
                df = df[df.index <= pd.to_datetime(end_date)]
            
            # Select only required columns
            df = df[required_cols]
            
            # Fill missing values
            df = df.ffill().bfill()
            
            st.success(f" Dimuat {len(df)} rekaman dari CSV")
            return df
            
        except Exception as e:
            st.error(f"Error memuat CSV: {str(e)}")
            return None
    else:
        # Yahoo Finance (default)
        start_date_str = start_date if start_date else "1962-01-01"
        # IMPORTANT: yfinance's `end` parameter is exclusive. When user requests a
        # freeze up to a specific date (inclusive), we must add one day so the
        # downloaded data includes that date. This prevents unexpected "earlier"
        # truncation of the raw data which would propagate through feature
        # engineering and dropna.
        if end_date:
            # make inclusive by adding one day
            end_dt = pd.to_datetime(end_date) + timedelta(days=1)
            end_label = f"{end_date} (inclusive)"
        else:
            end_dt = datetime.now()
            end_label = "now (real-time)"

        print(f"[LOAD DATA] Downloading from Yahoo Finance: {start_date_str} to {end_label}")
        df = yf.download("RTX", start=start_date_str, end=end_dt, progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.ffill().bfill()
        print(f"[LOAD DATA] Loaded {len(df)} records from {df.index[0].date()} to {df.index[-1].date()}")
        return df


def load_cached_metrics(freeze_date) -> dict | None:
    """Load precomputed metrics from CSV/Excel for a specific freeze date.

    This is used to display exactly the same evaluation numbers that were
    produced by the canonical script, instead of recomputing them on every rerun.
    """

    base_name = f"MAPE_HASIL_{freeze_date.strftime('%Y%m%d')}"
    candidate_files = [
        f"{base_name}.xlsx",
        f"{base_name}.csv",
    ]

    for file_name in candidate_files:
        if not os.path.exists(file_name):
            continue

        try:
            if file_name.lower().endswith('.xlsx'):
                result_df = pd.read_excel(file_name)
            else:
                result_df = pd.read_csv(file_name)

            metric_map = dict(zip(result_df['Metric'], result_df['Value']))

            def _parse_int(value):
                try:
                    return int(str(value).replace(',', '').strip())
                except Exception:
                    return None

            return {
                'metrics': {
                    'MAPE': float(metric_map.get('MAPE (%)', np.nan)),
                    'R2': float(metric_map.get('R² Score', np.nan)),
                    'MAE': float(metric_map.get('MAE ($)', np.nan)),
                    'RMSE': float(metric_map.get('RMSE ($)', np.nan)),
                    'Directional_Acc': float(metric_map.get('Directional Accuracy (%)', np.nan)),
                },
                'total_data': _parse_int(metric_map.get('Total Data')),
                'train_size': _parse_int(metric_map.get('Train Size')),
                'test_size': _parse_int(metric_map.get('Test Size')),
                'num_features': _parse_int(metric_map.get('Number of Features')),
                'source_file': file_name,
            }
        except Exception:
            continue

    return None


def engineer_features(df, sma_periods=[5, 10, 20]):
    """
    Feature Engineering - 43 Technical Indicators (SESUAI SKRIPSI)
    WITH PROPER DATA VALIDATION to prevent infinity/NaN errors
    
    Fixed to match thesis methodology exactly
    """
    df = df.copy()
    
    # =====================================================================
    # CRITICAL FIX: Prevent division by zero and infinity
    # =====================================================================
    df['Close'] = df['Close'].replace(0, np.nan)
    df['Volume'] = df['Volume'].replace(0, 1)  # Replace 0 volume with 1
    
    # ========== MOVING AVERAGES (12 features) ==========
    # 1-4. Moving Averages: SMA_5, SMA_10, SMA_20
    for period in [5, 10, 20]:
        df[f'SMA_{period}'] = df['Close'].rolling(period).mean()
    
    # 4-6. Exponential Moving Averages: EMA_5, EMA_10, EMA_20
    for period in [5, 10, 20]:
        df[f'EMA_{period}'] = df['Close'].ewm(span=period, adjust=False).mean()
    
    # Price position relative to moving averages
    df['Price_SMA_5'] = df['Close'] / (df['SMA_5'] + 1e-10)
    df['Price_SMA_10'] = df['Close'] / (df['SMA_10'] + 1e-10)
    df['Price_SMA_20'] = df['Close'] / (df['SMA_20'] + 1e-10)
    df['Price_EMA_20'] = df['Close'] / (df['EMA_20'] + 1e-10)
    
    # 7-9. MACD: MACD, MACD_Signal, MACD_Hist
    ema12 = df['Close'].ewm(span=12, adjust=False).mean()
    ema26 = df['Close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = ema12 - ema26
    df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    df['MACD_EMA_5'] = df['MACD'].ewm(span=5, adjust=False).mean()
    
    # 10. RSI (Relative Strength Index) - 2 features
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
    rs = gain / (loss + 1e-10)  # Prevent division by zero
    df['RSI'] = 100 - (100 / (1 + rs))
    df['RSI_EMA_14'] = df['RSI'].ewm(span=14, adjust=False).mean()
    
    # 11-14. Bollinger Bands: BB_Upper, BB_Lower, BB_Width, BB_Position - 6 features
    sma20 = df['Close'].rolling(20).mean()
    std20 = df['Close'].rolling(20).std()
    df['BB_Upper_20'] = sma20 + (2 * std20)
    df['BB_Lower_20'] = sma20 - (2 * std20)
    df['BB_Middle_20'] = sma20
    df['BB_Width_20'] = df['BB_Upper_20'] - df['BB_Lower_20']
    df['BB_Position_20'] = (df['Close'] - df['BB_Lower_20']) / (df['BB_Width_20'] + 1e-10)
    df['BB_Distance_20'] = (df['Close'] - df['BB_Middle_20']) / (sma20 + 1e-10)
    
    # 15-16. Stochastic Oscillator: Stoch_K, Stoch_D
    low_14 = df['Low'].rolling(14).min()
    high_14 = df['High'].rolling(14).max()
    df['Stochastic_K'] = 100 * (df['Close'] - low_14) / (high_14 - low_14 + 1e-10)
    df['Stochastic_D'] = df['Stochastic_K'].rolling(3).mean()
    
    # 17. ATR (Average True Range) - 2 features
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift())
    low_close = np.abs(df['Low'] - df['Close'].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['ATR'] = tr.rolling(14).mean()
    df['ATR_Percent'] = df['ATR'] / (df['Close'] + 1e-10)
    
    # 18-19. Volume: Volume_MA_10, Volume_Ratio - 4 features
    df['Volume_SMA_20'] = df['Volume'].rolling(20).mean()
    df['Volume_Ratio'] = df['Volume'] / (df['Volume_SMA_20'] + 1e-10)
    df['Volume_Change'] = df['Volume'].pct_change()
    df['Price_Volume'] = df['Close'] * df['Volume']
    
    # 20-22. Price Dynamics: Price_Change, Price_Change_5, High_Low_Pct
    df['Price_Change'] = df['Close'].pct_change()
    df['Price_Change_5'] = df['Close'].pct_change(5)
    df['High_Low_Pct'] = (df['High'] - df['Low']) / (df['Close'] + 1e-10)
    
    # ========== LAG FEATURES (3 features - SESUAI SKRIPSI) ==========
    df['Close_Lag_1'] = df['Close'].shift(1)
    df['Volume_Lag_1'] = df['Volume'].shift(1)
    df['Price_Change_Lag_1'] = df['Price_Change'].shift(1)
    
    # =====================================================================
    # CRITICAL FIX: Clean infinity and extreme values
    # =====================================================================
    df = df.replace([np.inf, -np.inf], np.nan)
    
    # Fill any remaining NaN with forward fill, then backward fill
    df = df.ffill().bfill()
    
    # 31-34. Time features (4 fitur) - bagian dari 43 fitur
    df['Day_of_Week'] = df.index.dayofweek
    df['Month'] = df.index.month
    df['Is_Month_End'] = (df.index.day >= 25).astype(int)
    df['Is_Month_Start'] = (df.index.day <= 5).astype(int)
    
    # 35-43. Additional features (Returns & Volatility)
    # Return-based features
    df['Return_1d'] = df['Close'].pct_change()
    df['Volatility_5d'] = df['Return_1d'].rolling(5).std()
    df['Volatility_20d'] = df['Return_1d'].rolling(20).std()
    df['Volume_Change'] = df['Volume'].pct_change()
    
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.ffill().bfill()
    
    return df


def _build_xgb_regressor():
    """Bangun konfigurasi XGBoost yang konsisten untuk training dan seleksi fitur."""
    return XGBRegressor(
        objective='reg:squarederror',
        n_estimators=500,
        max_depth=7,
        learning_rate=0.08,
        min_child_weight=10,
        gamma=0.0,
        subsample=0.8,
        colsample_bytree=0.8,
        reg_alpha=0.0,
        reg_lambda=1.0,
        tree_method='hist',
        n_jobs=1,
        importance_type='gain',
        random_state=42,
        verbosity=0,
    )


def _apply_feature_selection(X_train, y_train_pct, feature_cols, enabled=False, top_n=15, context="model"):
    """Pilih fitur terbaik berdasarkan importance XGBoost yang dihitung hanya dari data train."""
    feature_selection_info = {
        'enabled': bool(enabled),
        'method': 'none',
        'original_count': len(feature_cols),
        'selected_count': len(feature_cols),
        'top_features': feature_cols[:],
    }

    if not enabled or len(feature_cols) <= 1:
        return X_train.copy(), feature_cols[:], feature_selection_info

    selector_model = _build_xgb_regressor()
    selector_model.fit(X_train, y_train_pct)

    importances = pd.Series(selector_model.feature_importances_, index=feature_cols)
    if float(importances.sum()) <= 0:
        st.warning(f"[WARNING] {context}: feature importance bernilai nol, seleksi fitur dilewati.")
        feature_selection_info['method'] = 'fallback_all'
        return X_train.copy(), feature_cols[:], feature_selection_info

    ranked = importances.sort_values(ascending=False)
    top_n = max(1, min(int(top_n), len(ranked)))
    selected_feature_cols = ranked.head(top_n).index.tolist()

    feature_selection_info.update({
        'method': 'xgb_importance_top_n',
        'selected_count': len(selected_feature_cols),
        'top_features': ranked.head(min(10, len(ranked))).to_dict(),
    })

    st.info(
        f"[FEATURE SELECTION] {context}: memilih {len(selected_feature_cols)} dari {len(feature_cols)} fitur terbaik berdasarkan importance XGBoost."
    )

    return X_train[selected_feature_cols].copy(), selected_feature_cols, feature_selection_info


def train_model(df, feature_selection_enabled=False, feature_selection_top_n=15):
    """Train advanced model"""
    # Validate minimum data before feature engineering
    if len(df) < 50:
        st.error(f"[ERROR] Data tidak cukup: Only {len(df)} records found. Minimum 50 required.")
        st.warning("[WARNING] Silakan tingkatkan rentang data pelatihan (minimum 2-3 bulan recommended)")
        return None
    
    df = engineer_features(df)
    
    # Create target
    df['Target_PctChange'] = df['Close'].pct_change(1).shift(-1)
    df['Target_Harga'] = df['Close'].shift(-1)
    df['Current_Harga'] = df['Close']
    
    df = df.dropna()
    
    # Validate after feature engineering and dropna
    if len(df) < 30:
        st.error(f"[ERROR] Data tidak cukup setelah diproses: Only {len(df)} records. Perlu minimum 30.")
        st.warning("[WARNING] Lag features require data historis. Please increase training range to at least 3-6 bulan.")
        return None
    
    # Features (43 fitur sesuai penelitian - Tabel 4.2)
    # Yang DIGUNAKAN sebagai fitur model (43 fitur):
    # 1-6: SMA_5, SMA_10, SMA_20, EMA_5, EMA_10, EMA_20
    # 7-10: MACD, MACD_Signal, MACD_Hist, RSI
    # 11-16: BB_Upper, BB_Lower, BB_Width, BB_Position, Stoch_K, Stoch_D
    # 17-19: ATR, Volume_MA_10, Volume_Ratio
    # 20-22: Price_Change, Price_Change_5, High_Low_Pct
    # 23-30: Close_Lag_1/2/3/5, Volume_Lag_1/2/3/5
    # 31-34: Day_of_Week, Month, Is_Month_End, Is_Month_Start
    # + beberapa fitur tambahan
    
    # Exclude ONLY: raw OHLCV columns & target variables
    exclude_cols = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close',
                    'Target_PctChange', 'Target_Harga', 'Current_Harga']
    feature_cols = [col for col in df.columns if col not in exclude_cols]
    
    # Keep as DataFrame for easier manipulation
    X = df[feature_cols]
    y_pct = df['Target_PctChange'].values
    y_price = df['Target_Harga'].values
    current_prices = df['Current_Harga'].values
    
    # Split
    split_idx = int(len(X) * 0.85)
    X_train, X_test = X.iloc[:split_idx].copy(), X.iloc[split_idx:].copy()
    y_train_pct, y_test_pct = y_pct[:split_idx], y_pct[split_idx:]
    y_train_price, y_test_price = y_price[:split_idx], y_price[split_idx:]
    test_current_prices = current_prices[split_idx:split_idx+len(X_test)]
    test_actual_prices = y_price[split_idx:split_idx+len(X_test)]
    
    # Final validation before scaling
    if len(X_train) == 0 or len(X_test) == 0:
        st.error(f"[ERROR] Pembagian pelatihan/uji gagal: Train={len(X_train)}, Test={len(X_test)}")
        st.warning("[WARNING] Perlu lebih banyak data. Tingkatkan rentang pelatihan minimal 6 bulan.")
        return None
    
    # =====================================================================
    # CRITICAL FIX: Data validation before scaling (SESUAI SKRIPSI)
    # =====================================================================
    # Replace infinity with NaN
    X_train = X_train.replace([np.inf, -np.inf], np.nan)
    X_test = X_test.replace([np.inf, -np.inf], np.nan)
    
    # Fill NaN with column median (robust to outliers)
    X_train = X_train.fillna(X_train.median())
    X_test = X_test.fillna(X_train.median())  # Use training median for test set

    selected_X_train, selected_feature_cols, feature_selection_info = _apply_feature_selection(
        X_train,
        y_train_pct,
        feature_cols,
        enabled=feature_selection_enabled,
        top_n=feature_selection_top_n,
        context="Model utama",
    )
    X_test = X_test[selected_feature_cols].copy()
    
    # Clip extreme values to prevent scaling issues (±10 standard deviations)
    for col in selected_X_train.columns:
        mean_val = selected_X_train[col].mean()
        std_val = selected_X_train[col].std()
        if std_val > 0:
            selected_X_train[col] = selected_X_train[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)
            X_test[col] = X_test[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)
    
    # Scale with RobustScaler (as per thesis)
    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(selected_X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model with EXACT hyperparameters from thesis
    model = _build_xgb_regressor()
    
    model.fit(X_train_scaled, y_train_pct)
    
    # Evaluate
    y_pred_pct = model.predict(X_test_scaled)
    y_pred_price = test_current_prices * (1 + y_pred_pct)
    
    mape_price = mean_absolute_percentage_error(test_actual_prices, y_pred_price) * 100
    r2_price = r2_score(test_actual_prices, y_pred_price)
    mae_price = mean_absolute_error(test_actual_prices, y_pred_price)
    rmse_price = np.sqrt(mean_squared_error(test_actual_prices, y_pred_price))
    directional_acc = np.mean(np.sign(y_test_pct) == np.sign(y_pred_pct)) * 100
    
    return {
        'model': model,
        'scaler': scaler,
        'feature_cols': selected_feature_cols,
        'feature_selection': feature_selection_info,
        'df': df,
        'metrics': {
            'MAPE': mape_price,
            'R2': r2_price,
            'MAE': mae_price,
            'RMSE': rmse_price,
            'Directional_Acc': directional_acc
        },
        'test_data': {
            'actual_prices': test_actual_prices,
            'pred_prices': y_pred_price,
            'actual_pct': y_test_pct,
            'pred_pct': y_pred_pct
        }
    }


def predict_specific_date(df, model, scaler, feature_cols, target_date):
    """Predict price for specific date - v5: Proper Geometric Brownian Motion
    
    Uses proper GBM (standard in quantitative finance):
    S(t) = S(0) * exp((mu - sigma^2/2)*t + sigma*W(t))
    
    Where:
    - mu = annualized drift (from model + trend + historical)
    - sigma = annualized volatility (from historical data)
    - W(t) = Wiener process (cumulative random walk)
    """
    try:
        target_date_pd = pd.to_datetime(target_date)
        
        # Check if target date is in historical data
        if target_date_pd in df.index:
            actual_price = df.loc[target_date_pd, 'Close']
            return {
                'current_price': actual_price,
                'predicted_price': actual_price,
                'predictions': [],
                'hari_predicted': 0,
                'is_historical': True
            }, None
        
        # Filter data up to today
        df_filtered = df[df.index <= datetime.now()].copy()
        
        if len(df_filtered) < 50:
            return None, "Data tidak cukup untuk prediksi (minimum 50 hari diperlukan)"
        
        # Engineer features
        df_filtered = engineer_features(df_filtered)
        df_filtered = df_filtered.dropna()
        
        if len(df_filtered) == 0:
            return None, "Data kosong setelah feature engineering"
        
        current_price = df_filtered['Close'].iloc[-1]
        
        # Calculate business days to target
        calendar_days = (target_date_pd - df_filtered.index[-1]).days
        if calendar_days <= 0:
            return None, f"Tanggal target harus di masa depan (hari dari sekarang: {calendar_days})"
        
        business_days = max(int(np.busday_count(
            df_filtered.index[-1].date(), 
            target_date_pd.date()
        )), 1)
        
        np.random.seed(42)
        
        # ============================================================
        # STEP 1: Get model's single-step prediction
        # ============================================================
        X_latest = df_filtered[feature_cols].iloc[-1:].values
        X_scaled = scaler.transform(X_latest)
        model_pred_pct = model.predict(X_scaled)[0]
        
        # ============================================================
        # STEP 2: Historical statistics
        # ============================================================
        hist_returns = df_filtered['Close'].pct_change().dropna()
        daily_volatility = hist_returns.std()
        daily_mean_return = hist_returns.mean()
        
        # Recent trends (multiple timeframes)
        recent_5d = df_filtered['Close'].tail(5).pct_change().mean()
        recent_10d = df_filtered['Close'].tail(10).pct_change().mean()
        recent_20d = df_filtered['Close'].tail(20).pct_change().mean()
        recent_trend = (recent_5d * 0.5 + recent_10d * 0.3 + recent_20d * 0.2)
        
        # ============================================================
        # STEP 3: Calculate daily drift (mu) from ACTUAL DATA
        # ============================================================
        # Calculate annualized return from training data
        training_days = len(hist_returns)
        total_return = (df_filtered['Close'].iloc[-1] / df_filtered['Close'].iloc[0]) - 1
        annualized_return = ((1 + total_return) ** (252 / training_days)) - 1
        
        # Cap annualized return to realistic bounds for S&P 500 stocks
        # Historical S&P 500 average: ~10% per year
        # Defense stocks (RTX): typically 8-12% per year
        # Cap at 15% to prevent unrealistic extrapolation
        MAX_ANNUALIZED_RETURN = 0.15  # 15% per year
        MIN_ANNUALIZED_RETURN = -0.10  # -10% per year (bear market)
        
        annualized_return_capped = np.clip(annualized_return, MIN_ANNUALIZED_RETURN, MAX_ANNUALIZED_RETURN)
        expected_daily_return = annualized_return_capped / 252
        
        # DEBUG INFO
        print(f"[DEBUG PREDICTION] Training period: {df_filtered.index[0].date()} to {df_filtered.index[-1].date()}")
        print(f"[DEBUG] Training days: {training_days}, Total return: {total_return*100:.2f}%")
        print(f"[DEBUG] Annualized return RAW: {annualized_return*100:.2f}%, CAPPED: {annualized_return_capped*100:.2f}%")
        print(f"[DEBUG] Expected daily return: {expected_daily_return*100:.4f}%")
        print(f"[DEBUG] Recent trend: {recent_trend*100:.4f}%, Model pred: {model_pred_pct*100:.4f}%")
        
        # For stability, ensure minimum positive expected return
        # Already capped above, just ensure minimum floor
        expected_daily_return = max(expected_daily_return, 0.0001)  # Min 2.5% annual
        
        if business_days <= 5:
            # Short-term: Trust model signal heavily + recent momentum
            mu = model_pred_pct * 0.6 + recent_trend * 0.3 + expected_daily_return * 0.1
            print(f"[DEBUG] SHORT-TERM mu = {mu*100:.4f}% (60% model + 30% trend + 10% expected)")
        elif business_days <= 22:
            # Medium-term: Balanced approach
            model_component = model_pred_pct * 0.3
            trend_component = recent_trend * 0.2
            expected_component = expected_daily_return * 0.5
            mu = model_component + trend_component + expected_component
            print(f"[DEBUG] MEDIUM-TERM mu = {mu*100:.4f}% (30% model + 20% trend + 50% expected)")
        else:
            # Long-term (>22 days): Use expected return from training period
            # This now DEPENDS on training data range!
            mu = expected_daily_return * 0.8 + recent_20d * 0.2
            # Floor to prevent extreme negative drift
            mu = max(mu, expected_daily_return * 0.3)
            print(f"[DEBUG] LONG-TERM mu = {mu*100:.4f}% (80% expected + 20% trend, floor={expected_daily_return*0.3*100:.4f}%)")
        
        print(f"[DEBUG] Final daily drift: {mu*100:.4f}% per day")
        print(f"[DEBUG] Expected total return over {business_days} days: {(np.exp(mu * business_days) - 1)*100:.2f}%")
        
        # ============================================================
        # STEP 4: Generate GBM trajectory (proper random walk)
        # ============================================================
        # sigma = daily volatility (dampened for prediction)
        sigma = daily_volatility * 0.5  # Use 50% of historical vol for smoother predictions
        
        # Generate daily random shocks ONCE (proper Wiener process)
        daily_shocks = np.random.normal(0, 1, business_days)
        
        # Build cumulative path using proper GBM
        predictions = []
        last_date = df_filtered.index[-1]
        cumulative_log_return = 0.0
        
        for day in range(1, business_days + 1):
            # GBM daily log return: (mu - sigma^2/2)*dt + sigma*sqrt(dt)*Z
            dt = 1.0  # 1 trading day
            daily_log_return = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * daily_shocks[day - 1]
            
            # Accumulate (proper random walk - no error reset)
            cumulative_log_return += daily_log_return
            
            # Convert log return to price
            pred_price = current_price * np.exp(cumulative_log_return)
            
            # Safety bounds that scale with sqrt(time)
            # Using 2.5 standard deviations as bounds (covers 99% of normal distribution)
            max_move = 2.5 * sigma * np.sqrt(day)
            absolute_min = current_price * np.exp(-max_move)
            absolute_max = current_price * np.exp(max_move)
            
            # Additional hard caps
            absolute_min = max(absolute_min, current_price * 0.50)  # Never below -50%
            absolute_max = min(absolute_max, current_price * 2.00)  # Never above +100%
            
            pred_price = max(absolute_min, min(absolute_max, pred_price))
            
            # Confidence decreases with sqrt of horizon
            confidence = max(50, 98 - 48 * np.sqrt(day / business_days))
            
            # Calculate next business date
            pred_date = last_date + timedelta(days=1)
            while pred_date.weekday() >= 5:
                pred_date += timedelta(days=1)
            last_date = pred_date
            
            predictions.append({
                'date': pred_date,
                'price': pred_price,
                'change_pct': ((pred_price - current_price) / current_price) * 100,
                'confidence': confidence
            })
        
        final_prediction = predictions[-1]['price'] if predictions else current_price
        
        return {
            'current_price': current_price,
            'predicted_price': final_prediction,
            'predictions': predictions,
            'hari_predicted': business_days,
            'is_historical': False
        }, None
        
    except Exception as e:
        return None, f"Error dalam prediksi: {str(e)}"


def calculate_technical_signals(df):
    """Hitung technical indicators and signals"""
    latest = df.iloc[-1]
    
    # RSI Sinyal
    rsi = latest.get('RSI', 50)
    if rsi < 30:
        rsi_signal = ("BUY", "Oversold - Strong Buy Sinyal", "#10b981")
    elif rsi > 70:
        rsi_signal = ("SELL", "Overbought - Pertimbangkan Jual", "#ef4444")
    else:
        rsi_signal = ("HOLD", "Neutral Zone", "#fbbf24")
    
    # MACD Sinyal
    macd = latest.get('MACD', 0)
    if macd > 0:
        macd_signal = ("BUY", "Bullish Momentum", "#10b981")
    else:
        macd_signal = ("SELL", "Bearish Momentum", "#ef4444")
    
    # BB Sinyal
    bb_pos = latest.get('BB_Position', 0.5)
    if bb_pos < 0.2:
        bb_signal = ("BUY", "Near Rendaher Band - Potential Rebound", "#10b981")
    elif bb_pos > 0.8:
        bb_signal = ("SELL", "Near Upper Band - Potential Reversal", "#ef4444")
    else:
        bb_signal = ("HOLD", "Middle Range", "#fbbf24")
    
    # Moving Average Sinyal
    sma_5_10 = latest.get('SMA_5_10_Cross', 0)
    if sma_5_10 > 0.01:
        ma_signal = ("BUY", "Golden Cross - Bullish", "#10b981")
    elif sma_5_10 < -0.01:
        ma_signal = ("SELL", "Death Cross - Bearish", "#ef4444")
    else:
        ma_signal = ("HOLD", "No Clear Sinyal", "#fbbf24")
    
    return {
        'RSI': rsi_signal,
        'MACD': macd_signal,
        'BB': bb_signal,
        'MA': ma_signal,
        'rsi_value': rsi,
        'macd_value': macd,
        'bb_value': bb_pos
    }


def get_recommendation(signals, predicted_change, risk_tolerance):
    """Get final recommendation"""
    buy_count = sum(1 for sig in signals.values() if isinstance(sig, tuple) and sig[0] == "BUY")
    sell_count = sum(1 for sig in signals.values() if isinstance(sig, tuple) and sig[0] == "SELL")
    
    risk_multiplier = {
        "Sangat Rendah": 0.5,
        "Rendah": 0.7,
        "Sedang": 1.0,
        "Tinggi": 1.3,
        "Very Tinggi": 1.5
    }
    
    # Adjust based on predicted change
    if predicted_change > 3:
        buy_count += 1
    elif predicted_change < -3:
        sell_count += 1
    
    adjusted_buy = buy_count * risk_multiplier[risk_tolerance]
    
    if adjusted_buy >= 3:
        return "STRONG BUY", "", "#10b981", "Sinyal beli sangat kuat"
    elif buy_count > sell_count:
        return "BUY", "", "#10b981", "Sinyal beli cukup kuat"
    elif sell_count > buy_count:
        return "SELL", "", "#ef4444", "Pertimbangkan untuk menjual"
    else:
        return "HOLD", "", "#fbbf24", "Tunggu sinyal lebih jelas"


def predict_future(df, model, scaler, feature_cols, hari=7):
    """Predict future prices - v5: Proper Geometric Brownian Motion
    
    Same GBM approach as predict_specific_date.
    S(t) = S(0) * exp((mu - sigma^2/2)*t + sigma*W(t))
    """
    
    np.random.seed(42)
    predictions = []
    current_df = df.copy()
    
    # Engineer features once
    current_df = engineer_features(current_df)
    current_df = current_df.dropna()
    
    initial_price = current_df['Close'].iloc[-1]
    last_date = current_df.index[-1]
    
    # Model prediction
    X_latest = current_df[feature_cols].iloc[-1:].values
    X_scaled = scaler.transform(X_latest)
    model_pred_pct = model.predict(X_scaled)[0]
    
    # Historical statistics
    hist_returns = current_df['Close'].pct_change().dropna()
    daily_volatility = hist_returns.std()
    daily_mean_return = hist_returns.mean()
    
    recent_5d = current_df['Close'].tail(5).pct_change().mean()
    recent_10d = current_df['Close'].tail(10).pct_change().mean()
    recent_20d = current_df['Close'].tail(20).pct_change().mean()
    recent_trend = (recent_5d * 0.5 + recent_10d * 0.3 + recent_20d * 0.2)
    
    # Calculate expected return from ACTUAL training data
    training_days = len(hist_returns)
    total_return = (current_df['Close'].iloc[-1] / current_df['Close'].iloc[0]) - 1
    annualized_return = ((1 + total_return) ** (252 / training_days)) - 1
    
    # Cap annualized return to realistic bounds
    MAX_ANNUALIZED_RETURN = 0.15  # 15% per year max
    MIN_ANNUALIZED_RETURN = -0.10  # -10% per year min
    annualized_return_capped = np.clip(annualized_return, MIN_ANNUALIZED_RETURN, MAX_ANNUALIZED_RETURN)
    expected_daily_return = annualized_return_capped / 252
    expected_daily_return = max(expected_daily_return, 0.0001)  # Floor at 2.5% annual
    
    # Daily drift based on horizon - uses ACTUAL data statistics
    if hari <= 5:
        mu = model_pred_pct * 0.6 + recent_trend * 0.3 + expected_daily_return * 0.1
    elif hari <= 22:
        model_component = model_pred_pct * 0.3
        trend_component = recent_trend * 0.2
        expected_component = expected_daily_return * 0.5
        mu = model_component + trend_component + expected_component
    else:
        mu = expected_daily_return * 0.8 + recent_20d * 0.2
        mu = max(mu, expected_daily_return * 0.3)
    
    # GBM parameters
    sigma = daily_volatility * 0.5  # Dampened volatility
    daily_shocks = np.random.normal(0, 1, hari)
    
    cumulative_log_return = 0.0
    tracking_date = last_date
    
    for i in range(1, hari + 1):
        # GBM step
        dt = 1.0
        daily_log_return = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * daily_shocks[i - 1]
        cumulative_log_return += daily_log_return
        
        pred_price = initial_price * np.exp(cumulative_log_return)
        
        # Bounds: 2.5 sigma
        max_move = 2.5 * sigma * np.sqrt(i)
        absolute_min = max(current_df['Close'].iloc[-1] * np.exp(-max_move), initial_price * 0.50)
        absolute_max = min(current_df['Close'].iloc[-1] * np.exp(max_move), initial_price * 2.00)
        pred_price = max(absolute_min, min(absolute_max, pred_price))
        
        confidence = max(50, 98 - 48 * np.sqrt(i / hari))
        
        tracking_date = tracking_date + timedelta(days=1)
        while tracking_date.weekday() >= 5:
            tracking_date += timedelta(days=1)
        
        predictions.append({
            'date': tracking_date,
            'predicted_price': pred_price,
            'predicted_change_pct': ((pred_price - initial_price) / initial_price) * 100,
            'confidence': confidence
        })
    
    return pd.DataFrame(predictions)


# ========== NEWS & SENTIMENT ANALYSIS ==========

def get_stock_news(ticker="RTX", limit=10):
    """
    Ambil berita terbaru menggunakan NewsAPI (real news) atau demo data sebagai fallback
    
    Parameters:
    - ticker: Stock ticker symbol (default: RTX)
    - limit: Jumlah berita yang ditampilkan (default: 10)
    
    Returns:
    - DataFrame dengan kolom: title, publisher, link, published
    """
    
    newsapi_key = get_newsapi_key()

    # OPSI 1: Gunakan NewsAPI jika library tersedia dan API key tersedia
    if NEWSAPI_AVAILABLE and newsapi_key:
        try:
            st.info(f"🔄 Mengambil berita real-time dari NewsAPI...")
            newsapi = NewsApiClient(api_key=newsapi_key)

            # Reset debug state
            st.session_state.pop("newsapi_last_error", None)
            st.session_state.pop("newsapi_last_error_detail", None)
            st.session_state.pop("newsapi_last_error_type", None)

            # Catatan: Jangan kirim parameter tanggal (from/to). Pada beberapa plan NewsAPI,
            # penggunaan parameter ini sering memicu error `parameterInvalid`.

            # Hemat kuota & lebih stabil:
            # - Gunakan 1 request gabungan (OR) untuk dapat artikel terbaru
            # - Jika hasilnya kosong, fallback ke query lebih umum
            combined_query = (
                '("RTX Corporation" OR "Raytheon Technologies" OR Raytheon OR "RTX defense") '
                'AND (aerospace OR defense OR aviation OR missile OR "defense contractor" OR earnings OR contract)'
            )
            fallback_query = "RTX Corporation"
            
            # Keyword untuk FILTER OUT berita yang tidak relevan
            exclude_keywords = [
                'graphics card', 'GPU', 'gaming', 'NVIDIA', 'GeForce', 
                'graphics', 'video card', 'RTX 4090', 'RTX 3080', 'RTX 4080',
                'gaming pc', 'graphics processing', 'ray tracing',
                'AppControl', 'task manager', 'Windows'
            ]
            
            all_articles = []

            def _fetch(q: str):
                return newsapi.get_everything(
                    q=q,
                    language="en",
                    sort_by="publishedAt",
                    page_size=max(10, min(25, limit * 2)),
                )

            def _safe_fetch(q: str):
                try:
                    return _fetch(q)
                except Exception as e:
                    err_type, err_msg = classify_newsapi_error(e)
                    st.session_state["newsapi_last_error_type"] = err_type
                    st.session_state["newsapi_last_error"] = f"NewsAPI gagal ({err_msg})"
                    st.session_state["newsapi_last_error_detail"] = str(e)
                    return None

            # 1) Combined query
            response = _safe_fetch(combined_query)
            if response and response.get("status") == "ok":
                all_articles.extend(response.get("articles", []) or [])

            # 2) Fallback query if empty
            if not all_articles:
                response2 = _safe_fetch(fallback_query)
                if response2 and response2.get("status") == "ok":
                    all_articles.extend(response2.get("articles", []) or [])
            
            # Process articles
            if all_articles:
                news_list = []
                seen_titles = set()  # Hindari duplikasi
                
                for article in all_articles:
                    title = article.get('title', '')
                    description = article.get('description', '')
                    content = article.get('content', '')
                    
                    # Skip jika tidak ada title atau duplikat
                    if not title or title in seen_titles:
                        continue
                    
                    # FILTER: Skip jika mengandung keyword RTX graphics card
                    full_text = f"{title} {description} {content}".lower()
                    is_graphics_card = any(keyword.lower() in full_text for keyword in exclude_keywords)
                    
                    if is_graphics_card:
                        continue  # Skip berita tentang graphics card
                    
                    # FILTER: Prioritaskan berita yang menyebut aerospace/defense/Raytheon
                    is_relevant = any(word in full_text for word in [
                        'aerospace', 'defense', 'raytheon', 'aircraft', 
                        'missile', 'pratt whitney', 'collins aerospace',
                        'defense contractor', 'military', 'aviation'
                    ])
                    
                    # Skip jika tidak relevan (kecuali judul sangat jelas tentang RTX Corp)
                    if not is_relevant and 'rtx corporation' not in full_text:
                        continue
                    
                    seen_titles.add(title)
                    
                    publisher = article.get('source', {}).get('name', 'Unknown')
                    link = article.get('url', '#')
                    published_str = article.get('publishedAt', '')
                    
                    # Ambil description/summary
                    summary = description if description else (content[:300] if content else '')
                    
                    # Parse ISO timestamp
                    try:
                        if published_str:
                            published = datetime.strptime(published_str, '%Y-%m-%dT%H:%M:%SZ')
                        else:
                            published = datetime.now()
                    except:
                        published = datetime.now()
                    
                    news_list.append({
                        'title': title,
                        'publisher': publisher,
                        'link': link,
                        'published': published,
                        'summary': summary  # Tambahkan summary
                    })
                    
                    # Stop jika sudah cukup
                    if len(news_list) >= limit:
                        break
                
                if news_list:
                    st.success(f"✅ Berhasil mengambil {len(news_list)} berita relevan dari NewsAPI (aerospace & defense)")
                    return pd.DataFrame(news_list)
                else:
                    st.warning("⚠️ Tidak ada berita relevan tentang RTX Corporation (aerospace/defense) ditemukan.")
                    return get_demo_news(ticker)

            # Jika tidak ada artikel sama sekali, berikan info singkat agar tidak terlihat seperti "hanya notifikasi"
            last_err = st.session_state.get("newsapi_last_error_detail")
            if last_err:
                st.warning("⚠️ NewsAPI tidak dapat mengembalikan artikel. Aktifkan Debug Mode untuk melihat detail error.")
            else:
                st.warning("⚠️ NewsAPI tidak mengembalikan artikel untuk query saat ini.")
            return get_demo_news(ticker)
        
        except Exception as e:
            err_type, err_msg = classify_newsapi_error(e)
            err = str(e)

            if err_type == "auth_error":
                st.error("❌ NewsAPI: API key tidak valid / sudah kadaluarsa / salah konfigurasi.")
            elif err_type == "rate_limit":
                st.error("❌ NewsAPI: Request terkena rate limit. Coba lagi nanti.")
            elif err_type == "dns_error":
                st.error("❌ NewsAPI: DNS gagal resolve newsapi.org (NameResolutionError).")
                st.info(
                    "Periksa koneksi internet/DNS di mesin yang menjalankan Streamlit. "
                    "Jika perlu, ganti DNS ke 1.1.1.1 atau 8.8.8.8 lalu restart aplikasi."
                )
            elif err_type in {"timeout", "network_error"}:
                st.error("❌ NewsAPI: koneksi jaringan ke server gagal atau timeout.")
            else:
                st.error(f"❌ NewsAPI Error: {err}")

            st.session_state["newsapi_last_error_type"] = err_type
            st.session_state["newsapi_last_error"] = f"NewsAPI Error ({err_msg})"
            st.session_state["newsapi_last_error_detail"] = err
            return get_demo_news(ticker)
    
    # OPSI 2: Beri pesan yang akurat jika tidak bisa pakai NewsAPI
    if not NEWSAPI_AVAILABLE:
        st.warning(
            "⚠️ Library NewsAPI belum tersedia di environment Streamlit yang sedang dipakai. "
            "Solusi: install `newsapi-python` di environment itu, atau jalankan Streamlit dari `.venv`."
        )
    elif not newsapi_key:
        st.warning(
            "⚠️ NEWSAPI_KEY belum diset. Tambahkan ke `.streamlit/secrets.toml` atau set environment variable `NEWSAPI_KEY`."
        )

    return get_demo_news(ticker)


def get_demo_news(ticker="RTX"):
    """Fallback jika NewsAPI gagal/tidak tersedia.

    Catatan: Berita fiktif sengaja tidak digunakan (sesuai kebijakan di kode).
    """
    st.info("ℹ️ Tidak dapat mengambil berita saat ini. Silakan coba lagi nanti.")
    return pd.DataFrame(columns=['title', 'publisher', 'link', 'published'])
    
    # BERITA FIKTIF DIHAPUS - Hanya gunakan NewsAPI
    demo_news_DISABLED = [
        {
            'title': 'RTX Corporation Reports Strong Q4 Earnings, Beating Analyst Expectations',
            'publisher': 'Reuters',
            'link': 'https://www.reuters.com',
            'published': datetime.now() - timedelta(hours=2),
            'summary': 'RTX Corporation announced its fourth-quarter earnings today, surpassing Wall Street expectations with revenue of $18.5 billion and earnings per share of $1.35. The aerospace and defense giant attributed its strong performance to increased demand for commercial aircraft engines and robust defense contracts. CEO Greg Hayes stated that the company is well-positioned for continued growth in 2026, with a backlog of orders exceeding $175 billion.'
        },
        {
            'title': 'Defense Contractor RTX Secures $2.5B Military Contract for Advanced Missile Systems',
            'publisher': 'Bloomberg',
            'link': 'https://www.bloomberg.com',
            'published': datetime.now() - timedelta(hours=5),
            'summary': 'The U.S. Department of Defense awarded RTX Corporation a $2.5 billion contract to develop and produce next-generation air-to-air missiles. The contract, which spans five years, includes provisions for international sales to allied nations. This contract reinforces RTX\'s position as a leading defense contractor and is expected to create over 1,500 new jobs across multiple facilities.'
        },
        {
            'title': 'RTX Corporation Faces Supply Chain Challenges in Aerospace Division',
            'publisher': 'CNBC',
            'link': 'https://www.cnbc.com',
            'published': datetime.now() - timedelta(hours=8),
            'summary': 'RTX Corporation disclosed ongoing supply chain disruptions affecting its Pratt & Whitney division, particularly in the production of commercial jet engines. The company cited semiconductor shortages and delays in receiving specialized materials as primary concerns. Management announced contingency plans and expects the issues to gradually resolve by the second quarter of 2026.'
        },
        {
            'title': 'RTX Announces New Partnership with NASA for Space Exploration Technologies',
            'publisher': 'Wall Street Journal',
            'link': 'https://www.wsj.com',
            'published': datetime.now() - timedelta(hours=12),
            'summary': 'RTX Corporation and NASA have entered into a strategic partnership to develop advanced propulsion systems for future deep-space missions. The collaboration will focus on creating more efficient and powerful rocket engines for lunar and Mars exploration programs. RTX will invest $300 million in research and development over the next three years as part of this initiative.'
        },
        {
            'title': 'Investors Bullish on RTX Stock as Defense Spending Increases',
            'publisher': 'MarketWatch',
            'link': 'https://www.marketwatch.com',
            'published': datetime.now() - timedelta(hours=18),
            'summary': 'Wall Street analysts are increasingly optimistic about RTX Corporation\'s prospects as global defense budgets continue to rise. Several major investment firms have upgraded their price targets for RTX stock, citing the company\'s strong order book and expanding international presence. The average analyst price target has been raised to $135 per share, representing a potential 15% upside from current levels.'
        },
        {
            'title': 'RTX Corporation Faces Regulatory Scrutiny Over Defense Export Compliance',
            'publisher': 'Financial Times',
            'link': 'https://www.ft.com',
            'published': datetime.now() - timedelta(days=1),
            'summary': 'Federal regulators have launched an investigation into RTX Corporation\'s compliance with international arms export regulations. The probe focuses on potential violations related to the sale of defense technologies to certain foreign nations. RTX has stated it is cooperating fully with investigators and maintains that all exports were conducted in accordance with applicable laws and regulations.'
        },
        {
            'title': 'RTX Technologies Division Unveils Revolutionary Jet Engine Design',
            'publisher': 'Aviation Week',
            'link': 'https://www.aviationweek.com',
            'published': datetime.now() - timedelta(days=1, hours=4),
            'summary': 'Pratt & Whitney, RTX Corporation\'s engine division, revealed a groundbreaking new turbofan engine design that promises to reduce fuel consumption by 25% compared to current models. The innovative engine incorporates advanced materials and aerodynamic improvements that could revolutionize commercial aviation. Major airlines have already expressed strong interest, with preliminary orders expected to exceed $10 billion.'
        },
        {
            'title': 'RTX Stock Downgraded by Morgan Stanley Amid Market Volatility Concerns',
            'publisher': 'Yahoo Finance',
            'link': 'https://finance.yahoo.com',
            'published': datetime.now() - timedelta(days=1, hours=10),
            'summary': 'Morgan Stanley downgraded RTX Corporation shares from "Overweight" to "Equal Weight," citing concerns about broader market volatility and potential headwinds in the commercial aerospace sector. The investment bank reduced its price target to $115, noting that while RTX\'s fundamentals remain solid, near-term market uncertainty warrants a more cautious stance. RTX shares fell 2.3% following the announcement.'
        },
        {
            'title': 'RTX Corporation Expands Global Footprint with New Manufacturing Facility in Asia',
            'publisher': 'Forbes',
            'link': 'https://www.forbes.com',
            'published': datetime.now() - timedelta(days=2),
            'summary': 'RTX Corporation announced plans to construct a state-of-the-art manufacturing facility in Singapore, representing a $800 million investment. The new plant will focus on producing advanced aerospace components and is expected to become operational by late 2027. This expansion aligns with RTX\'s strategy to strengthen its presence in the rapidly growing Asia-Pacific market.'
        },
        {
            'title': 'RTX and Lockheed Martin Collaborate on Next-Generation Hypersonic Weapons',
            'publisher': 'Defense News',
            'link': 'https://www.defensenews.com',
            'published': datetime.now() - timedelta(days=2, hours=6),
            'summary': 'RTX Corporation and Lockheed Martin have formed a joint venture to develop hypersonic weapons systems for the U.S. military. The partnership will combine RTX\'s missile expertise with Lockheed\'s hypersonic flight technology. The Department of Defense has indicated strong support for the project, which could result in contracts worth billions of dollars over the next decade.'
        },
        {
            'title': 'RTX Corporation Faces Lawsuit Over Alleged Defective Aircraft Components',
            'publisher': 'Reuters',
            'link': 'https://www.reuters.com',
            'published': datetime.now() - timedelta(days=2, hours=12),
            'summary': 'A class-action lawsuit has been filed against RTX Corporation by several airlines, alleging that certain aircraft engine components were defective and caused operational disruptions. The plaintiffs are seeking $500 million in damages for maintenance costs and lost revenue. RTX has denied the allegations and stated it stands behind the quality and safety of all its products.'
        },
        {
            'title': 'RTX Dividend Increase Signals Confidence in Long-Term Growth Strategy',
            'publisher': 'Seeking Alpha',
            'link': 'https://seekingalpha.com',
            'published': datetime.now() - timedelta(days=3),
            'summary': 'RTX Corporation\'s board of directors approved a 5% increase in the company\'s quarterly dividend, raising it to $0.63 per share. This marks the 15th consecutive year of dividend growth, demonstrating management\'s confidence in the company\'s financial strength and future prospects. The announcement was well-received by investors, with shares rising 1.8% in after-hours trading.'
        },
        {
            'title': 'RTX Corporation Invests $500M in Artificial Intelligence for Defense Systems',
            'publisher': 'TechCrunch',
            'link': 'https://techcrunch.com',
            'published': datetime.now() - timedelta(days=3, hours=8),
            'summary': 'RTX Corporation unveiled a major initiative to integrate artificial intelligence into its defense systems, committing $500 million to AI research and development. The program will focus on autonomous systems, predictive maintenance, and enhanced targeting capabilities. RTX has partnered with several leading AI startups and academic institutions to accelerate innovation in this critical area.'
        },
        {
            'title': 'Analysts Mixed on RTX Outlook as Geopolitical Tensions Impact Order Book',
            'publisher': 'Barrons',
            'link': 'https://www.barrons.com',
            'published': datetime.now() - timedelta(days=4),
            'summary': 'Wall Street analysts are divided on RTX Corporation\'s near-term prospects as shifting geopolitical dynamics create uncertainty in defense spending patterns. While some analysts point to increased tensions as a driver for higher defense budgets, others worry about potential budget constraints and changing priorities. The consensus rating remains at "Hold" with a price target range of $110-$130.'
        },
        {
            'title': 'RTX Corporation Commits to Net-Zero Carbon Emissions by 2050',
            'publisher': 'Environmental Leader',
            'link': 'https://www.environmentalleader.com',
            'published': datetime.now() - timedelta(days=4, hours=12),
            'summary': 'RTX Corporation announced an ambitious plan to achieve net-zero carbon emissions across all operations by 2050. The company outlined specific targets including a 50% reduction in greenhouse gas emissions by 2030 and 100% renewable energy use in manufacturing facilities by 2035. Environmental advocates praised the commitment while emphasizing the need for concrete action and accountability.'
        }
    ]
    
    return pd.DataFrame(demo_news)


@st.cache_data(ttl=86400)  # Cache 24 jam untuk translate
def translate_to_indonesian(text):
    """Translate teks ke bahasa Indonesia"""
    try:
        if not text or len(text.strip()) == 0:
            return text
        
        # Split jika terlalu panjang (Google Translate max 5000 chars)
        if len(text) > 4500:
            # Split by sentences
            sentences = text.split('. ')
            translated_sentences = []
            current_chunk = ""
            
            for sentence in sentences:
                if len(current_chunk) + len(sentence) < 4500:
                    current_chunk += sentence + '. '
                else:
                    if current_chunk:
                        translated = GoogleTranslator(source='en', target='id').translate(current_chunk)
                        translated_sentences.append(translated)
                    current_chunk = sentence + '. '
            
            if current_chunk:
                translated = GoogleTranslator(source='en', target='id').translate(current_chunk)
                translated_sentences.append(translated)
            
            return ' '.join(translated_sentences)
        else:
            return GoogleTranslator(source='en', target='id').translate(text)
    except Exception as e:
        # Jika translate gagal, return original text
        return text


def analyze_sentiment(text):
    """Analisis sentimen menggunakan VADER"""
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(text)
    
    # Compound score: -1 (most negative) to +1 (most positive)
    compound = scores['compound']
    
    if compound >= 0.05:
        sentiment = 'Positif'
        color = '#10b981'  # Green
        icon = '[+]'
    elif compound <= -0.05:
        sentiment = 'Negatif'
        color = '#ef4444'  # Red
        icon = '[-]'
    else:
        sentiment = 'Netral'
        color = '#6b7280'  # Gray
        icon = '->'
    
    return {
        'sentiment': sentiment,
        'score': compound,
        'color': color,
        'icon': icon,
        'positive': scores['pos'],
        'negative': scores['neg'],
        'neutral': scores['neu']
    }


def get_sentiment_impact(sentiment_score):
    """Estimasi dampak sentimen terhadap harga"""
    if sentiment_score >= 0.5:
        return "Dampak Positif Kuat", "Berita sangat positif, kemungkinan harga naik"
    elif sentiment_score >= 0.05:
        return "Dampak Positif Moderat", "Berita cenderung positif"
    elif sentiment_score <= -0.5:
        return "Dampak Negatif Kuat", "Berita sangat negatif, kemungkinan harga turun"
    elif sentiment_score <= -0.05:
        return "Dampak Negatif Moderat", "Berita cenderung negatif"
    else:
        return "Dampak Minimal", "Berita netral, dampak kecil terhadap harga"


def _build_rtx_news_query(ticker="RTX"):
    ticker = str(ticker).strip().upper() or "RTX"
    return (
        f'("{ticker}" OR "{ticker} Corporation" OR "Raytheon Technologies" OR Raytheon OR "RTX defense") '
        'AND (aerospace OR defense OR aviation OR missile OR "defense contractor" OR earnings OR contract OR results OR guidance)'
    )


def _iter_month_chunks(start_dt, end_dt):
    current = pd.to_datetime(start_dt).normalize()
    end_dt = pd.to_datetime(end_dt).normalize()

    while current <= end_dt:
        chunk_end = (current + pd.offsets.MonthEnd(0)).normalize()
        if chunk_end > end_dt:
            chunk_end = end_dt
        yield current, chunk_end
        current = chunk_end + pd.Timedelta(days=1)


@st.cache_data(ttl=3600, show_spinner="Mengambil berita historis...")
def fetch_historical_news(ticker="RTX", start_date=None, end_date=None, max_days=365):
    """Ambil berita historis dalam rentang tanggal tertentu.

    NewsAPI tidak selalu punya cakupan sangat lama. Karena itu, jendela
    pencarian dibatasi agar tetap realistis dan aman untuk pemakaian di dashboard.
    """

    columns = ['title', 'publisher', 'link', 'published', 'summary', 'news_date']
    newsapi_key = get_newsapi_key()

    if not NEWSAPI_AVAILABLE or not newsapi_key:
        return pd.DataFrame(columns=columns)

    end_dt = pd.to_datetime(end_date).normalize() if end_date else pd.to_datetime(datetime.now()).normalize()
    if start_date:
        start_dt = pd.to_datetime(start_date).normalize()
    else:
        start_dt = end_dt - pd.Timedelta(days=max_days - 1)

    if (end_dt - start_dt).days + 1 > max_days:
        start_dt = end_dt - pd.Timedelta(days=max_days - 1)

    query_list = [
        _build_rtx_news_query(ticker),
        f'("{ticker}" OR "Raytheon" OR "Raytheon Technologies" OR "Pratt Whitney")',
        f'("{ticker}" OR "Raytheon" OR "aerospace" OR "defense")',
        f'("{ticker}" OR "Raytheon" OR "RTX Corporation" OR "Pratt & Whitney")',
    ]
    exclude_keywords = [
        'graphics card', 'GPU', 'gaming', 'NVIDIA', 'GeForce',
        'graphics', 'video card', 'RTX 4090', 'RTX 3080', 'RTX 4080',
        'gaming pc', 'graphics processing', 'ray tracing',
        'AppControl', 'task manager', 'Windows'
    ]

    try:
        newsapi = NewsApiClient(api_key=newsapi_key)
    except Exception:
        return pd.DataFrame(columns=columns)

    rows = []
    seen_titles = set()

    articles = []
    query_error = None

    for query in query_list:
        try:
            response = newsapi.get_everything(
                q=query,
                language="en",
                sort_by="publishedAt",
                page_size=100,
                page=1,
            )
        except Exception as e:
            query_error = e
            err_type, _ = classify_newsapi_error(e)
            if err_type in {"auth_error", "rate_limit", "dns_error", "timeout", "network_error"}:
                st.session_state["newsapi_last_error_type"] = err_type
                st.session_state["newsapi_last_error_detail"] = str(e)
                return pd.DataFrame(columns=columns)

            if err_type == "parameter_error":
                try:
                    response = newsapi.get_everything(
                        q=query,
                        language="en",
                        sort_by="publishedAt",
                        page_size=100,
                        page=1,
                    )
                except Exception as e2:
                    query_error = e2
                    continue
            else:
                continue

        if response and response.get("status") == "ok":
            page_articles = response.get("articles", []) or []
        else:
            page_articles = []

        if page_articles:
            articles.extend(page_articles)
            break

    if query_error and not articles:
        st.session_state["newsapi_last_error_detail"] = str(query_error)

    for article in articles:
        title = article.get('title', '')
        if not title or title in seen_titles:
            continue

        description = article.get('description', '')
        content = article.get('content', '')
        full_text = f"{title} {description} {content}".lower()

        if any(keyword.lower() in full_text for keyword in exclude_keywords):
            continue

        if not any(word in full_text for word in [
            'aerospace', 'defense', 'raytheon', 'aircraft',
            'missile', 'pratt whitney', 'collins aerospace',
            'defense contractor', 'military', 'aviation'
        ]) and 'rtx corporation' not in full_text:
            continue

        published_str = article.get('publishedAt', '')
        try:
            published = datetime.strptime(published_str, '%Y-%m-%dT%H:%M:%SZ') if published_str else datetime.now()
        except Exception:
            published = datetime.now()

        published_norm = pd.to_datetime(published).normalize()

        rows.append({
            'title': title,
            'publisher': article.get('source', {}).get('name', 'Unknown'),
            'link': article.get('url', '#'),
            'published': published,
            'summary': description if description else (content[:300] if content else ''),
            'news_date': published_norm,
        })
        seen_titles.add(title)

    if not rows:
        return pd.DataFrame(columns=columns)

    return pd.DataFrame(rows, columns=columns)


def aggregate_news_by_date(news_df):
    """Ubah berita mentah menjadi fitur harian berbasis sentimen."""

    columns = [
        'Date', 'News_Count', 'News_Positive', 'News_Negative', 'News_Neutral',
        'News_Sentiment_Sum', 'News_Sentiment_Avg', 'News_Bullish_Ratio',
        'News_Bearish_Ratio', 'News_Has_News'
    ]

    if news_df is None or news_df.empty:
        return pd.DataFrame(columns=columns)

    work_df = news_df.copy()
    work_df['title'] = work_df['title'].fillna('').astype(str)
    work_df['sentiment_data'] = work_df['title'].apply(analyze_sentiment)
    work_df['sentiment'] = work_df['sentiment_data'].apply(lambda x: x['sentiment'])
    work_df['score'] = work_df['sentiment_data'].apply(lambda x: x['score'])

    grouped = work_df.groupby('news_date').agg(
        News_Count=('title', 'count'),
        News_Positive=('sentiment', lambda s: int((s == 'Positif').sum())),
        News_Negative=('sentiment', lambda s: int((s == 'Negatif').sum())),
        News_Neutral=('sentiment', lambda s: int((s == 'Netral').sum())),
        News_Sentiment_Sum=('score', 'sum'),
        News_Sentiment_Avg=('score', 'mean'),
    ).reset_index().rename(columns={'news_date': 'Date'})

    grouped['News_Bullish_Ratio'] = grouped['News_Positive'] / grouped['News_Count']
    grouped['News_Bearish_Ratio'] = grouped['News_Negative'] / grouped['News_Count']
    grouped['News_Has_News'] = 1

    return grouped[columns]


def build_hybrid_dataset(df, freeze_end_date=None, news_history_days=365, fill_missing_with_zero=True):
    """Gabungkan fitur teknikal dan non-teknikal pada level tanggal."""

    featured_df = engineer_features(df).copy().reset_index()
    if 'index' in featured_df.columns:
        featured_df = featured_df.rename(columns={'index': 'Date'})
    elif 'level_0' in featured_df.columns:
        featured_df = featured_df.rename(columns={'level_0': 'Date'})

    featured_df['Date'] = pd.to_datetime(featured_df['Date']).dt.normalize()

    price_end = pd.to_datetime(freeze_end_date).normalize() if freeze_end_date else featured_df['Date'].max()
    price_start = featured_df['Date'].min()
    news_start = max(price_start, price_end - pd.Timedelta(days=max(news_history_days - 1, 0)))

    raw_news = fetch_historical_news(
        ticker='RTX',
        start_date=news_start,
        end_date=price_end,
        max_days=news_history_days,
    )
    daily_news = aggregate_news_by_date(raw_news)

    merged = featured_df.merge(daily_news, on='Date', how='left')

    news_fill_cols = [
        'News_Count', 'News_Positive', 'News_Negative', 'News_Neutral',
        'News_Sentiment_Sum', 'News_Sentiment_Avg', 'News_Bullish_Ratio',
        'News_Bearish_Ratio', 'News_Has_News'
    ]

    if fill_missing_with_zero:
        for col in news_fill_cols:
            merged[col] = merged[col].fillna(0)
    else:
        merged['News_Has_News'] = merged['News_Has_News'].fillna(0)

    return merged, {
        'news_rows_raw': len(raw_news),
        'news_rows_daily': len(daily_news),
        'news_start': news_start,
        'news_end': price_end,
        'coverage_days': int((price_end - news_start).days) + 1,
    }


def train_hybrid_model(df, freeze_end_date=None, news_history_days=30, overlap_only=False, feature_selection_enabled=True, feature_selection_top_n=5):
    """
    IMPLEMENTASI KETAT PoC SKRIPSI:
    1. Paksa batas minimum 10 baris data.
    2. Pisahkan fitur teknikal dan fitur sentimen.
    3. Pilih HANYA 5 fitur teknikal terbaik.
    4. Kunci matriks: Wajib (6) + Teknikal Terpilih (5) + Sentimen (9).
    5. Pemotongan paksa 40 data terakhir untuk menyeimbangkan API.
    """
    hybrid_df, hybrid_meta = build_hybrid_dataset(
        df,
        freeze_end_date=freeze_end_date,
        news_history_days=news_history_days,
        fill_missing_with_zero=True,
    )

    hybrid_df['Target_PctChange'] = hybrid_df['Close'].pct_change(1).shift(-1)
    hybrid_df['Target_Harga'] = hybrid_df['Close'].shift(-1)
    hybrid_df['Current_Harga'] = hybrid_df['Close']

    if 'Price' not in hybrid_df.columns:
        hybrid_df['Price'] = hybrid_df['Close']

    # =========================================================
    # KODE BARU: PAKSA PEMOTONGAN DATA UNTUK PoC
    # Abaikan rentang tahunan dari sidebar, ambil 40 hari bursa 
    # terakhir saja agar seimbang dengan 30 hari berita NewsAPI
    # =========================================================
    hybrid_df = hybrid_df.tail(40)

    if overlap_only:
        news_rows = int(hybrid_df['News_Has_News'].sum()) if 'News_Has_News' in hybrid_df.columns else 0
        if news_rows > 0:
            hybrid_df = hybrid_df[hybrid_df['News_Has_News'] > 0].copy()
        else:
            st.warning("Tidak ada berita historis. Mode overlap-only dialihkan ke full history dengan neutral fill.")

    hybrid_df = hybrid_df.dropna()

    # 1. BATAS MINIMUM PoC (10 Baris)
    if len(hybrid_df) < 10:
        st.error(f"[ERROR] Data hybrid tidak cukup setelah diproses: Only {len(hybrid_df)} records.")
        return None

    # 2. DEFINISI ATURAN MATRIKS
    mandatory_cols = ['Price', 'Close', 'High', 'Low', 'Open', 'Volume']
    sentiment_cols = [
        'News_Count', 'News_Positive', 'News_Negative', 'News_Neutral',
        'News_Sentiment_Sum', 'News_Sentiment_Avg', 'News_Bullish_Ratio',
        'News_Bearish_Ratio', 'News_Has_News'
    ]
    
    # Kecualikan semua kolom wajib, sentimen, dan target untuk mencari KANDIDAT TEKNIKAL
    exclude_all = mandatory_cols + sentiment_cols + ['Adj Close', 'Date', 'Target_PctChange', 'Target_Harga', 'Current_Harga']
    tech_candidate_cols = [col for col in hybrid_df.columns if col not in exclude_all]

    y_pct = hybrid_df['Target_PctChange'].values
    y_price = hybrid_df['Target_Harga'].values
    current_prices = hybrid_df['Current_Harga'].values

    split_idx = int(len(hybrid_df) * 0.85)
    
    # 3. SELEKSI FITUR (HANYA PADA INDIKATOR TEKNIKAL)
    X_train_tech = hybrid_df[tech_candidate_cols].iloc[:split_idx].copy()
    y_train_pct = y_pct[:split_idx]
    
    X_train_tech = X_train_tech.replace([np.inf, -np.inf], np.nan).fillna(X_train_tech.median())

    # Pilih 5 indikator teknikal terbaik (Top 5)
    _, selected_tech_cols, feature_selection_info = _apply_feature_selection(
        X_train_tech, y_train_pct, tech_candidate_cols, enabled=True, top_n=5, context="Hybrid Tech Selection"
    )

    # 4. PENYUSUNAN MATRIKS AKHIR (URUTAN MUTLAK)
    final_feature_cols = mandatory_cols + selected_tech_cols + sentiment_cols

    X_train_final = hybrid_df.iloc[:split_idx][final_feature_cols].copy()
    X_test_final = hybrid_df.iloc[split_idx:][final_feature_cols].copy()

    # Persiapan Target Test
    y_test_pct = y_pct[split_idx:]
    test_current_prices = current_prices[split_idx:]
    test_actual_prices = y_price[split_idx:]

    X_train_final = X_train_final.replace([np.inf, -np.inf], np.nan).fillna(X_train_final.median())
    X_test_final = X_test_final.replace([np.inf, -np.inf], np.nan).fillna(X_train_final.median())

    for col in final_feature_cols:
        mean_val = X_train_final[col].mean()
        std_val = X_train_final[col].std()
        if std_val > 0:
            X_train_final[col] = X_train_final[col].clip(mean_val - 10 * std_val, mean_val + 10 * std_val)
            X_test_final[col] = X_test_final[col].clip(mean_val - 10 * std_val, mean_val + 10 * std_val)

    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train_final)
    X_test_scaled = scaler.transform(X_test_final)

    model = _build_xgb_regressor()
    model.fit(X_train_scaled, y_train_pct)

    y_pred_pct = model.predict(X_test_scaled)
    y_pred_price = test_current_prices * (1 + y_pred_pct)

    return {
        'model': model,
        'scaler': scaler,
        'feature_cols': final_feature_cols,
        'feature_selection': feature_selection_info,
        'df': hybrid_df,
        'hybrid_meta': hybrid_meta,
        'metrics': {
            'MAPE': mean_absolute_percentage_error(test_actual_prices, y_pred_price) * 100,
            'R2': r2_score(test_actual_prices, y_pred_price),
            'MAE': mean_absolute_error(test_actual_prices, y_pred_price),
            'RMSE': np.sqrt(mean_squared_error(test_actual_prices, y_pred_price)),
            'Directional_Acc': np.mean(np.sign(y_test_pct) == np.sign(y_pred_pct)) * 100,
        },
        'test_data': {
            'actual_prices': test_actual_prices, 'pred_prices': y_pred_price, 
            'actual_pct': y_test_pct, 'pred_pct': y_pred_pct,
        }
    }


# ========== MAIN APP ==========

def main():
    # Header - FUTURISTIC DESIGN
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%); 
                padding: 3rem 2rem; 
                border-radius: 20px; 
                margin-bottom: 2rem;
                box-shadow: 0 20px 60px rgba(102, 126, 234, 0.4);
                border: 2px solid rgba(255, 255, 255, 0.2);
                position: relative;
                overflow: hidden;'>
        <div style='position: absolute; top: 0; left: 0; right: 0; bottom: 0; 
                    background: url("data:image/svg+xml,%3Csvg width=\'100\' height=\'100\' xmlns=\'http://www.w3.org/2000/svg\'%3E%3Cpath d=\'M0 0 L50 50 L0 100 L50 100 L100 50 L50 0 Z\' fill=\'rgba(255,255,255,0.03)\'/%3E%3C/svg%3E");
                    opacity: 0.3;'></div>
        <h1 style='color: white; 
                   text-align: center; 
                   margin: 0; 
                   font-family: "Orbitron", sans-serif;
                   font-weight: 900;
                   font-size: 3rem;
                   text-shadow: 0 0 20px rgba(255, 255, 255, 0.5),
                               0 0 40px rgba(255, 255, 255, 0.3);
                   letter-spacing: 3px;'>
            PREDIKSI SAHAM RTX CORPORATION
        </h1>
        <p style='color: rgba(255, 255, 255, 0.95); 
                  text-align: center; 
                  margin-top: 1rem; 
                  font-size: 1.3rem;
                  font-family: "Rajdhani", sans-serif;
                  font-weight: 500;
                  letter-spacing: 2px;'>
            PENDEKATAN PERUBAHAN PERSENTASE LANJUTAN
        </p>
        <div style='text-align: center; margin-top: 1.5rem;'>
            <span style='background: rgba(255, 255, 255, 0.2);
                        padding: 8px 20px;
                        border-radius: 25px;
                        font-size: 0.9rem;
                        font-family: "Rajdhani", sans-serif;
                        font-weight: 700;
                        letter-spacing: 1px;
                        border: 1px solid rgba(255, 255, 255, 0.3);'>
                DIDUKUNG OLEH XGBOOST ML
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar - FUTURISTIC
    with st.sidebar:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #667eea, #764ba2);
                    padding: 1.5rem;
                    border-radius: 15px;
                    margin-bottom: 1rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);'>
            <h2 style='color: white; 
                       text-align: center; 
                       margin: 0;
                       font-family: "Orbitron", sans-serif;
                       font-weight: 700;
                       text-shadow: 0 0 10px rgba(255, 255, 255, 0.5);'>
                PENGATURAN
            </h2>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Data Source Selection
        st.markdown("""
        <div style='background: rgba(139, 92, 246, 0.1);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(139, 92, 246, 0.3);
                    margin-bottom: 1rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 500;
                      font-size: 1.1rem;
                      margin: 0;'>
                Sumber Data
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        data_source = st.radio(
            "Pilih Sumber Data",
            ["Yahoo Finance (Real-time)", "File CSV Lokal"],
            index=0
        )
        
        csv_file_path = None
        if data_source == "File CSV Lokal":
            st.info("[INFO] File CSV harus berisi kolom: ['Open', 'Tinggi', 'Rendah', 'Close', 'Volume']")
            
            # Check for existing CSV files
            import os
            # Filter for data historis files only (exclude processed/prediction files)
            csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and 
                        'HISTORICAL' in f.upper() and 'RTX' in f.upper()]
            
            if not csv_files:
                # Fallback: show all RTX CSV files
                csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and 'RTX' in f.upper()]
            
            if csv_files:
                csv_file_path = st.selectbox("Pilih File CSV", csv_files)
                
                # Preview CSV columns
                try:
                    preview_df = pd.read_csv(csv_file_path, nrows=5)
                    st.info(f"[INFO] Kolom dalam file: {list(preview_df.columns)}")
                    
                    required_cols = ['Open', 'Tinggi', 'Rendah', 'Close', 'Volume']
                    has_required = all(col in preview_df.columns for col in required_cols)
                    
                    if has_required:
                        st.success(f"[SUCCESS] File data historis valid!")
                    else:
                        st.warning("[WARNING] File ini mungkin tidak berisi data OHLCV. Silakan pilih RTX_HISTORICAL_DATA.csv")
                except:
                    pass
            else:
                st.warning("[WARNING] Tidak ada file CSV RTX di direktori saat ini")
                csv_file_path = st.text_input("Masukkan path file CSV:", "RTX_HISTORICAL_DATA.csv")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # ===== FREEZE DATA SECTION =====
        st.markdown("""
        <div style='background: rgba(234, 179, 8, 0.12);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(234, 179, 8, 0.45);
                    margin-bottom: 0.5rem;'>
            <p style='color: rgba(255, 255, 255, 0.95); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 700;
                      font-size: 1.1rem;
                      margin: 0;'>
                 Freeze Data
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        freeze_mode = st.toggle(
            "Freeze Data",
            value=True,
            help="Jika aktif, data dibatasi hingga tanggal tertentu sehingga metrik model konsisten dengan dokumentasi penelitian skripsi."
        )
        
        if freeze_mode:
            freeze_end_date = st.date_input(
                "Tanggal Akhir Data (Freeze)",
                value=datetime(2026, 1, 14).date(),
                min_value=datetime(2010, 1, 1).date(),
                max_value=datetime.now().date(),
                help="Data hanya akan diunduh hingga tanggal ini. Default: 14 Jan 2026 (sesuai evaluasi skripsi)."
            )
            st.success(f" Data dibekukan s.d. **{freeze_end_date.strftime('%d %b %Y')}**")
            reference_date = freeze_end_date
        else:
            freeze_end_date = None
            reference_date = datetime.now().date()
            st.info("Mode Real-Time: data selalu terbaru dari Yahoo Finance")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Tanggal Prediction Settings
        st.markdown("""
        <div style='background: rgba(102, 126, 234, 0.1);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    margin-bottom: 1rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 500;
                      font-size: 1.1rem;
                      margin: 0;'>
                Tanggal Prediksi
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        prediction_date = st.date_input(
            "Tanggal Target",
            value=reference_date + timedelta(days=7),
            min_value=reference_date + timedelta(days=1),
            max_value=reference_date + timedelta(days=365)
        )
        
        days_ahead = (prediction_date - reference_date).days
        st.metric("Hari ke Depan", f"{days_ahead} hari")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Data Historis Range
        st.markdown("""
        <div style='background: rgba(102, 126, 234, 0.1);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    margin-bottom: 1rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 500;
                      font-size: 1.1rem;
                      margin: 0;'>
                Rentang Data Pelatihan
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        if freeze_mode:
            # Freeze ON: otomatis gunakan SEMUA data historis sejak 1962
            start_date_str_training = "1962-01-01"
            total_days = (reference_date - datetime(1962, 1, 1).date()).days
            st.success("""
            **DATA HISTORIS PENUH (1962 – Freeze)** — **SESUAI SKRIPSI**
            - Seluruh data sejak 2 April 1962 digunakan
            - Konsisten dengan penelitian (15.846 records)
            - Split 85:15 → Training ~13.469 / Testing ~2.377
            """)
            st.info(f"Pelatihan dari: **1962-01-01** s.d. **{freeze_end_date.strftime('%Y-%m-%d')}** ({total_days:,} hari)")
        else:
            # Real-time mode: biarkan user atur manual
            col1, col2 = st.columns([2, 1])
            with col1:
                time_unit = st.selectbox(
                    "Satuan Waktu",
                    ["Hari", "Minggu", "Bulan", "Tahun"],
                    index=3
                )
            with col2:
                if time_unit == "Hari":
                    time_value = st.number_input("Jumlah", min_value=90, max_value=3650, value=1095, step=30)
                elif time_unit == "Minggu":
                    time_value = st.number_input("Jumlah", min_value=12, max_value=520, value=156, step=4)
                elif time_unit == "Bulan":
                    time_value = st.number_input("Jumlah", min_value=3, max_value=800, value=36, step=1)
                else:  # Tahun
                    time_value = st.number_input("Jumlah", min_value=1, max_value=70, value=10, step=1)
            
            if time_unit == "Hari":
                total_days = time_value
            elif time_unit == "Minggu":
                total_days = time_value * 7
            elif time_unit == "Bulan":
                total_days = time_value * 30
            else:
                total_days = time_value * 365
            
            reference_dt = datetime.combine(reference_date, datetime.min.time())
            start_date_training_dt = reference_dt - timedelta(days=total_days)
            start_date_str_training = start_date_training_dt.strftime('%Y-%m-%d')
            
            st.info(f"Pelatihan dari: **{start_date_str_training}** ({total_days:,} hari)")
            
            if total_days < 90:
                st.error("**KRITIS: DATA TERLALU SEDIKIT** (< 3 bulan) — Model tidak bisa dilatih")
            elif total_days < 365:
                st.warning("**DATA KURANG** — Rekomendasi minimum 1 tahun")
            elif total_days < 730:
                st.warning("**RENTANG KECIL** (< 2 tahun) — Akurasi moderat")
            elif total_days <= 1825:
                st.success(" **RENTANG OPTIMAL** (3-5 tahun)")
            elif total_days <= 2555:
                st.info("**RENTANG BAGUS** (5-7 tahun) — Pelatihan robust")
            else:
                st.success("**DATA HISTORIS LUAS** (> 7 tahun) — Banyak pola historis")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Forecast Settings
        st.markdown("""
        <div style='background: rgba(102, 126, 234, 0.1);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    margin-bottom: 1rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 500;
                      font-size: 1.1rem;
                      margin: 0;'>
                 Pengaturan Prakiraan
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        forecast_hari = st.slider("Horison Prakiraan (Hari)", 1, 30, 7)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Risk Tolerance
        st.markdown("""
        <div style='background: rgba(245, 158, 11, 0.1);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(245, 158, 11, 0.3);
                    margin-bottom: 1rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 500;
                      font-size: 1.1rem;
                      margin: 0;'>
                [!] Toleransi Risiko
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        risk_tolerance = st.select_slider(
            "Tingkat Risiko",
            options=["Sangat Rendah", "Rendah", "Sedang", "Tinggi", "Sangat Tinggi"],
            value="Sedang"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        if st.button(" MUAT ULANG DATA", type="primary", width='stretch'):
            st.cache_data.clear()
            st.rerun()
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Model info
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(5, 150, 105, 0.2));
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(16, 185, 129, 0.3);'>
            <p style='color: #6ee7b7; 
                      font-family: "Rajdhani", sans-serif;
                      font-weight: 700;
                      font-size: 0.9rem;
                      margin: 0 0 0.5rem 0;'>
                 INFO MODEL
            </p>
            <p style='color: rgba(255, 255, 255, 0.8);
                      font-size: 0.85rem;
                      line-height: 1.6;
                      margin: 0;'>
                <strong>Algoritma:</strong> XGBoost<br>
                <strong>Target:</strong> % Perubahan Harga<br>
                <strong>Fitur:</strong> 43 Indikator Teknikal<br>
                <strong>Split:</strong> 85% Train / 15% Test<br>
                <strong>Data:</strong> {'Freeze s.d. ' + freeze_end_date.strftime('%d %b %Y') if freeze_mode else 'Real-Time'}
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### Pengaturan Feature Selection")
        feature_selection_enabled = st.checkbox(
            "Aktifkan Feature Selection",
            value=False,
            help="Jika aktif, model hanya dilatih dengan fitur paling penting berdasarkan importance XGBoost dari data train.",
            key="main_feature_selection_enabled",
        )
        feature_selection_top_n = st.slider(
            "Jumlah fitur terpilih",
            min_value=5,
            max_value=43,
            value=15,
            step=1,
            disabled=not feature_selection_enabled,
            help="Jumlah fitur terbaik yang dipakai saat feature selection aktif.",
            key="main_feature_selection_top_n",
        )
        if feature_selection_enabled:
            st.info(f"Feature selection aktif: model akan memakai {feature_selection_top_n} fitur teratas dari 43 fitur teknikal.")
        else:
            st.caption("Feature selection nonaktif: model memakai seluruh fitur yang tersedia.")
    
    # Load data with custom date range, source, and optional freeze end date
    with st.spinner(" Memuat data..."):
        freeze_date_str = freeze_end_date.strftime('%Y-%m-%d') if freeze_mode else None
        
        # Determine source and file
        if data_source == "File CSV Lokal":
            df = load_data(start_date=start_date_str_training, source="Local CSV", csv_file=csv_file_path, end_date=freeze_date_str)
        else:
            df = load_data(start_date=start_date_str_training, source="Yahoo Finance", csv_file=None, end_date=freeze_date_str)
    
    # Check if data loaded successfully
    if df is None or df.empty:
        st.error(" Gagal memuat data. Silakan periksa pengaturan sumber data Anda.")
        st.stop()

    cached_result = load_cached_metrics(freeze_end_date) if freeze_mode else None
    
    # Train model
    with st.spinner(" Melatih model..."):
        results = train_model(
            df,
            feature_selection_enabled=feature_selection_enabled,
            feature_selection_top_n=feature_selection_top_n,
        )
    
    # Check if training failed
    if results is None:
        st.stop()
    
    # Get metrics from results
    metrics = results['metrics']
    num_features = len(results['feature_cols'])
    model_df = results['df']
    feature_selection_info = results.get('feature_selection', {})
    split_idx_model = int(len(model_df) * 0.85)
    train_size_model = split_idx_model
    test_size_model = len(model_df) - split_idx_model

    # Keep one source of truth for displayed metrics: current model results.
    # This prevents mismatches between header cards and tab performance cards.
    display_total_data = len(model_df)
    display_train_size = train_size_model
    display_test_size = test_size_model

    # Display data source info (raw + cleaned model data used for thesis-aligned metrics)
    freeze_badge = f" <strong>FREEZE</strong> s.d. {freeze_end_date.strftime('%d %b %Y')}" if freeze_mode else " <strong>REAL-TIME</strong>"
    freeze_border = "rgba(234, 179, 8, 0.4)" if freeze_mode else "rgba(59, 130, 246, 0.3)"
    freeze_bg = "rgba(234, 179, 8, 0.08)" if freeze_mode else "rgba(59, 130, 246, 0.1)"
    st.markdown(f"""
    <div style='background: {freeze_bg};
                padding: 0.8rem;
                border-radius: 10px;
                border: 1px solid {freeze_border};
                margin-bottom: 1rem;'>
        <p style='color: rgba(255, 255, 255, 0.9); 
                  font-family: "Rajdhani", sans-serif;
                  font-size: 0.9rem;
                  margin: 0;'>
            {freeze_badge}<br>
             <strong>Sumber Data:</strong> {data_source}<br>
             <strong>Rentang Data Mentah:</strong> {df.index[0].strftime('%Y-%m-%d')} sampai {df.index[-1].strftime('%Y-%m-%d')}<br>
             <strong>Total Rekaman Mentah:</strong> {len(df):,} hari<br>
             <strong>Rentang Data Bersih (dipakai model):</strong> {model_df.index[0].strftime('%Y-%m-%d')} sampai {model_df.index[-1].strftime('%Y-%m-%d')}<br>
             <strong>Total Rekaman Bersih:</strong> {display_total_data:,} hari<br>
             <strong>Split Model:</strong> Train {display_train_size:,} | Test {display_test_size:,}<br>
             <strong>Feature Selection:</strong> {'Aktif' if feature_selection_info.get('enabled') else 'Nonaktif'}
             {' - ' + str(feature_selection_info.get('selected_count', num_features)) + ' fitur terpilih' if feature_selection_info.get('enabled') else ''}<br>
             <strong>Penutupan Terakhir:</strong> ${df['Close'].iloc[-1]:.2f}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Performance highlight box - DYNAMIC METRICS from calculated model
    freeze_subtitle = f" Data bersih model s.d. {model_df.index[-1].strftime('%d %b %Y')}"
   # if freeze_mode and cached_result and cached_result.get('source_file'):
    #    freeze_subtitle += f" • dari {cached_result['source_file']}"
   # elif not freeze_mode:
     #   freeze_subtitle = " Real-Time"
    st.markdown(f"""
    <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(5, 150, 105, 0.2));
                padding: 1.5rem;
                border-radius: 15px;
                margin-bottom: 2rem;
                backdrop-filter: blur(10px);'>
        <div style='text-align: center; margin-bottom: 0.5rem;'>
            <span style='font-family: "Rajdhani", sans-serif; font-size: 0.85rem; color: #6ee7b7; letter-spacing: 1px;'>{freeze_subtitle}</span>
        </div>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;'>
            <div style='text-align: center;'>
                <div class='neon-text' style='font-size: 2.5rem; font-weight: 900; color: #10b981;'>{metrics['MAPE']:.2f}%</div>
                <div style='font-family: "Rajdhani", sans-serif; font-size: 1rem; color: rgba(255, 255, 255, 0.8);'>Error MAPE</div>
            </div>
            <div style='text-align: center;'>
                <div class='neon-text' style='font-size: 2.5rem; font-weight: 900; color: #10b981;'>{metrics['R2']:.4f}</div>
                <div style='font-family: "Rajdhani", sans-serif; font-size: 1rem; color: rgba(255, 255, 255, 0.8);'>Skor R²</div>
            </div>
            <div style='text-align: center;'>
                <div class='neon-text' style='font-size: 2.5rem; font-weight: 900; color: #10b981;'>{num_features}</div>
                <div style='font-family: "Rajdhani", sans-serif; font-size: 1rem; color: rgba(255, 255, 255, 0.8);'>Fitur</div>
                <div style='font-size: 0.8rem; color: #6ee7b7;'>TEKNIKAL + LAG</div>
            </div>
            <div style='text-align: center;'>
                <div class='neon-text' style='font-size: 2.5rem; font-weight: 900; color: #10b981;'>{metrics['Directional_Acc']:.1f}%</div>
                <div style='font-family: "Rajdhani", sans-serif; font-size: 1rem; color: rgba(255, 255, 255, 0.8);'>Akurasi Arah</div>
                <div style='font-size: 0.8rem; color: #6ee7b7;'>LEBIH BAIK DARI ACAK</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9 = st.tabs([
        "Ringkasan",
        "Prediksi Tanggal Spesifik",
        "Analisis Performa",
        "Prakiraan Masa Depan",
        "Analisis Teknikal",
        "Kalkulator Investasi",
        "Analisis Berita & Sentimen",
        "Hybrid Dataset",
        "Optimasi Parameter SMA"
    ])
    
    # TAB 1: Overview
    with tab1:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'>STATUS SAHAM TERKINI</h2>", unsafe_allow_html=True)
        
        latest_price = df['Close'].iloc[-1]
        prev_price = df['Close'].iloc[-2]
        price_change = ((latest_price - prev_price) / prev_price) * 100
        
        col1, col2, col3, col4 = st.columns(4)
        
        change_color = "#10b981" if price_change > 0 else "#ef4444"
        change_icon = "[+]" if price_change > 0 else "[-]"
        
        with col1:
            st.markdown(f"""
            <div class='metric-card animated-card'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 0.9rem; 
                            color: rgba(255, 255, 255, 0.7);
                            margin-bottom: 0.5rem;'>
                    HARGA SAAT INI
                </div>
                <div style='font-family: "Orbitron", sans-serif;
                            font-size: 2.2rem;
                            font-weight: 900;
                            color: white;
                            text-shadow: 0 0 10px rgba(102, 126, 234, 0.5);'>
                    ${latest_price:.2f}
                </div>
                <div style='font-size: 1rem; 
                            color: {change_color};
                            font-weight: 700;
                            margin-top: 0.5rem;'>
                    {change_icon} {price_change:+.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='metric-card animated-card' style='animation-delay: 0.1s;'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 0.9rem; 
                            color: rgba(255, 255, 255, 0.7);
                            margin-bottom: 0.5rem;'>
                    VOLUME
                </div>
                <div style='font-family: "Orbitron", sans-serif;
                            font-size: 2.2rem;
                            font-weight: 900;
                            color: white;
                            text-shadow: 0 0 10px rgba(102, 126, 234, 0.5);'>
                    {df['Volume'].iloc[-1]/1000000:.1f}M
                </div>
                <div style='font-size: 0.85rem; 
                            color: rgba(255, 255, 255, 0.6);
                            margin-top: 0.5rem;'>
                    Volume Perdagangan
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            high_52w = df['High'].tail(252).max()
            st.markdown(f"""
            <div class='metric-card animated-card' style='animation-delay: 0.2s;'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 0.9rem; 
                            color: rgba(255, 255, 255, 0.7);
                            margin-bottom: 0.5rem;'>
                     TERTINGGI 52M
                </div>
                <div style='font-family: "Orbitron", sans-serif;
                            font-size: 2.2rem;
                            font-weight: 900;
                            color: #10b981;
                            text-shadow: 0 0 10px rgba(16, 185, 129, 0.5);'>
                    ${high_52w:.2f}
                </div>
                <div style='font-size: 0.85rem; 
                            color: rgba(255, 255, 255, 0.6);
                            margin-top: 0.5rem;'>
                    Tertinggi Tahun
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            low_52w = df['Low'].tail(252).min()
            st.markdown(f"""
            <div class='metric-card animated-card' style='animation-delay: 0.3s;'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 0.9rem; 
                            color: rgba(255, 255, 255, 0.7);
                            margin-bottom: 0.5rem;'>
                     TERENDAH 52M
                </div>
                <div style='font-family: "Orbitron", sans-serif;
                            font-size: 2.2rem;
                            font-weight: 900;
                            color: #ef4444;
                            text-shadow: 0 0 10px rgba(239, 68, 68, 0.5);'>
                    ${low_52w:.2f}
                </div>
                <div style='font-size: 0.85rem; 
                            color: rgba(255, 255, 255, 0.6);
                            margin-top: 0.5rem;'>
                    Terendah Tahun
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Harga chart
        st.markdown("<h3 class='neon-text'>RIWAYAT HARGA (6 BULAN)</h3>", unsafe_allow_html=True)
        fig = go.Figure()
        recent_df = df.tail(126)
        fig.add_trace(go.Candlestick(
            x=recent_df.index,
            open=recent_df['Open'],
            high=recent_df['High'],
            low=recent_df['Low'],
            close=recent_df['Close'],
            name='RTX'
        ))
        fig.update_layout(height=400, xaxis_rangeslider_visible=False)
        st.plotly_chart(fig, width='stretch')
        
        # Additional market info
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_volume = df['Volume'].tail(20).mean()
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(37, 99, 235, 0.2));
                        padding: 1rem;
                        border-radius: 10px;
                        border: 1px solid rgba(59, 130, 246, 0.3);
                        text-align: center;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Avg Volume (20D)</div>
                <div style='font-size: 1.5rem; font-weight: 700; color: #60a5fa; margin-top: 0.5rem;'>
                    {avg_volume/1000000:.2f}M
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            volatility = df['Close'].pct_change().tail(20).std() * 100
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(245, 158, 11, 0.2), rgba(217, 119, 6, 0.2));
                        padding: 1rem;
                        border-radius: 10px;
                        border: 1px solid rgba(245, 158, 11, 0.3);
                        text-align: center;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Volatilitas (20D)</div>
                <div style='font-size: 1.5rem; font-weight: 700; color: #fbbf24; margin-top: 0.5rem;'>
                    {volatility:.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            momentum = ((df['Close'].iloc[-1] - df['Close'].iloc[-21]) / df['Close'].iloc[-21]) * 100
            momentum_color = "#10b981" if momentum > 0 else "#ef4444"
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(139, 92, 246, 0.2), rgba(124, 58, 237, 0.2));
                        padding: 1rem;
                        border-radius: 10px;
                        border: 1px solid rgba(139, 92, 246, 0.3);
                        text-align: center;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Momentum (21D)</div>
                <div style='font-size: 1.5rem; font-weight: 700; color: {momentum_color}; margin-top: 0.5rem;'>
                    {momentum:+.2f}%
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # TAB 2: Specific Tanggal Prediction
    with tab2:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'>PREDIKSI HARGA UNTUK TANGGAL SPESIFIK</h2>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2), rgba(118, 75, 162, 0.2));
                    padding: 1.5rem;
                    border-radius: 15px;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    margin-bottom: 2rem;'>
            <p style='color: rgba(255, 255, 255, 0.9); 
                      font-size: 1.1rem;
                      text-align: center;
                      margin: 0;'>
                 Tanggal Target: <strong>{prediction_date.strftime('%A, %B %d, %Y')}</strong><br>
                 Data: <strong>{df.index[0].strftime('%Y-%m-%d')}</strong> s.d. <strong>{df.index[-1].strftime('%Y-%m-%d')}</strong> ({len(df):,} records)<br>
                 Hari ke Depan: <strong>{days_ahead} hari</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Make prediction for specific date
        pred_result, error = predict_specific_date(
            df, 
            results['model'], 
            results['scaler'], 
            results['feature_cols'],
            prediction_date
        )
        
        if pred_result:
            current = pred_result['current_price']
            predicted = pred_result['predicted_price']
            change_pct = ((predicted - current) / current) * 100
            change_color = "#10b981" if change_pct > 0 else "#ef4444"
            change_icon = "[+]" if change_pct > 0 else "[-]"
            
            # DEBUG: Show prediction details (remove after verification)
            with st.expander(" Debug: Detail Prediksi", expanded=False):
                st.write(f"**Harga Awal:** ${current:.2f}")
                st.write(f"**Prediksi Akhir:** ${predicted:.2f}")
                st.write(f"**Total Perubahan:** {change_pct:.2f}%")
                st.write(f"**Hari Terprediksi:** {pred_result.get('hari_predicted', 'N/A')}")
                if pred_result.get('predictions'):
                    for i, p in enumerate(pred_result['predictions']):
                        st.write(f"  Hari {i+1}: ${p['price']:.2f} (change: {p['change_pct']:.3f}%)")
            
            # Check if it's data historis
            if pred_result.get('is_historical', False):
                st.info("""
                 **Data Historis Available**  
                The selected date is in the data historis. Showing actual price instead of prediction.
                """)
            
            # Display prediction
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"""
                <div class='glowing-border' style='background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(37, 99, 235, 0.3));
                            padding: 2rem;
                            border-radius: 15px;
                            text-align: center;'>
                    <div style='font-size: 1rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 1rem;'>
                         HARGA SAAT INI
                    </div>
                    <div class='neon-text' style='font-size: 3rem; font-weight: 900; color: #60a5fa;'>
                        ${current:.2f}
                    </div>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;'>
                        SAMPAI HARI INI
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(5, 150, 105, 0.3));
                            padding: 2rem;
                            border-radius: 15px;
                            text-align: center;'>
                    <div style='font-size: 1rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 1rem;'>
                         HARGA PREDIKSI
                    </div>
                    <div class='neon-text' style='font-size: 3rem; font-weight: 900; color: {change_color};'>
                        ${predicted:.2f}
                    </div>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;'>
                        PADA {prediction_date.strftime('%Y-%m-%d')}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class='glowing-border' style='background: linear-gradient(135deg, rgba(245, 158, 11, 0.3), rgba(217, 119, 6, 0.3));
                            padding: 2rem;
                            border-radius: 15px;
                            text-align: center;'>
                    <div style='font-size: 1rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 1rem;'>
                        {change_icon} EKSPETASI PERUBAHAN
                    </div>
                    <div class='neon-text' style='font-size: 3rem; font-weight: 900; color: {change_color};'>
                        {change_pct:+.2f}%
                    </div>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.5rem;'>
                        ${predicted - current:+.2f}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            # Get technical signals
            df_with_features = engineer_features(df)
            signals = calculate_technical_signals(df_with_features)
            recommendation, icon, color, desc = get_recommendation(signals, change_pct, risk_tolerance)
            
            # Recommendation
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(102, 126, 234, 0.2), rgba(118, 75, 162, 0.2));
                        padding: 2rem;
                        border-radius: 15px;
                        text-align: center;
                        margin-bottom: 2rem;'>
                <div style='font-size: 1.2rem; color: rgba(255, 255, 255, 0.8); margin-bottom: 1rem;'>
                     REKOMENDASI INVESTASI
                </div>
                <div class='neon-text' style='font-size: 3rem; font-weight: 900; color: {color}; margin: 1rem 0;'>
                    {recommendation}
                </div>
                <div style='font-size: 1.1rem; color: rgba(255, 255, 255, 0.7);'>
                    {desc}
                </div>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.5); margin-top: 1rem;'>
                    Risk Tolerance: {risk_tolerance} | Forecast Days: {days_ahead}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Warning for long-term predictions
            if days_ahead > 30:
                st.warning("""
                [!] **Long-term Prediction Notice**  
                Predictions beyond 30 hari have significantly lower accuracy due to market uncertainty.
                Use with caution and consider multiple scenarios.
                """)
            
            # Warning if prediction is too extreme
            if abs(change_pct) > 20:
                st.warning(f"""
                [!] **Extreme Prediction Alert**  
                The predicted change of {change_pct:+.2f}% is unusually high. This could indicate:
                - Tinggi market volatility expected
                - Model uncertainty for this timeframe
                - Consider waiting for more data or reducing investment amount
                """)
            
            # Display prediction confidence
            if days_ahead <= 7:
                confidence = "Tinggi (1-7 hari)"
                conf_color = "#10b981"
            elif days_ahead <= 14:
                confidence = "Sedang (8-14 hari)"
                conf_color = "#fbbf24"
            elif days_ahead <= 30:
                confidence = "Rendah (15-30 hari)"
                conf_color = "#f59e0b"
            else:
                confidence = "Sangat Rendah (30+ hari)"
                conf_color = "#ef4444"
            
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
                        padding: 1rem;
                        border-radius: 10px;
                        border: 1px solid rgba(255, 255, 255, 0.1);
                        text-align: center;
                        margin-bottom: 2rem;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>
                    Prediction Confidence
                </div>
                <div style='font-size: 1.5rem; font-weight: 700; color: {conf_color}; margin-top: 0.5rem;'>
                    {confidence}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Chart
            st.markdown("<h3 class='neon-text'> PRICE TRAJECTORY</h3>", unsafe_allow_html=True)
            
            fig = go.Figure()
            
            # Historical
            historical = df.tail(60)
            fig.add_trace(go.Scatter(
                x=historical.index,
                y=historical['Close'],
                mode='lines',
                name='Historical',
                line=dict(color='#3b82f6', width=2)
            ))
            
            # Predictions
            if pred_result['predictions']:
                pred_dates = [p['date'] for p in pred_result['predictions']]
                pred_prices = [p['price'] for p in pred_result['predictions']]
                
                fig.add_trace(go.Scatter(
                    x=pred_dates,
                    y=pred_prices,
                    mode='lines+markers',
                    name='Prediksi',
                    line=dict(color='#10b981', width=3, dash='dash'),
                    marker=dict(size=8, color='#10b981')
                ))
            
            fig.update_layout(
                height=400,
                hovermode='x unified',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(gridcolor='rgba(255,255,255,0.1)')
            )
            st.plotly_chart(fig, width='stretch')
            
        else:
            st.error(f"Error making prediction: {error}")
    
    # TAB 3: Performance (renamed from tab2)
    with tab3:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'> ANALISIS PEFORMA MODEL</h2>", unsafe_allow_html=True)
        
        # Reuse the same metrics selected above so values stay consistent.
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(5, 150, 105, 0.3));
                        padding: 1.5rem;
                        border-radius: 15px;
                        text-align: center;
                        backdrop-filter: blur(10px);'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 1rem; 
                            color: #6ee7b7;
                            margin-bottom: 0.5rem;
                            font-weight: 700;'>
                     MAPE ERROR
                </div>
                <div class='neon-text' style='font-size: 3rem; 
                            font-weight: 900; 
                            color: #10b981;
                            margin: 1rem 0;'>
                    {metrics['MAPE']:.2f}%
                </div>
                <div style='background: rgba(16, 185, 129, 0.2);
                            padding: 0.5rem;
                            border-radius: 20px;
                            font-size: 0.85rem;
                            color: #6ee7b7;
                            font-weight: 700;'>
                     SANGAT BAIK
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(5, 150, 105, 0.3));
                        padding: 1.5rem;
                        border-radius: 15px;
                        text-align: center;
                        backdrop-filter: blur(10px);'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 1rem; 
                            color: #6ee7b7;
                            margin-bottom: 0.5rem;
                            font-weight: 700;'>
                     R² SCORE
                </div>
                <div class='neon-text' style='font-size: 3rem; 
                            font-weight: 900; 
                            color: #10b981;
                            margin: 1rem 0;'>
                    {metrics['R2']:.4f}
                </div>
                <div style='background: rgba(16, 185, 129, 0.2);
                            padding: 0.5rem;
                            border-radius: 20px;
                            font-size: 0.85rem;
                            color: #6ee7b7;
                            font-weight: 700;'>
                     LUAR BIASA
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(5, 150, 105, 0.3));
                        padding: 1.5rem;
                        border-radius: 15px;
                        text-align: center;
                        backdrop-filter: blur(10px);'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 1rem; 
                            color: #6ee7b7;
                            margin-bottom: 0.5rem;
                            font-weight: 700;'>
                     MAE
                </div>
                <div class='neon-text' style='font-size: 3rem; 
                            font-weight: 900; 
                            color: #10b981;
                            margin: 1rem 0;'>
                    ${metrics['MAE']:.2f}
                </div>
                <div style='background: rgba(16, 185, 129, 0.2);
                            padding: 0.5rem;
                            border-radius: 20px;
                            font-size: 0.75rem;
                            color: #6ee7b7;
                            font-weight: 700;'>
                    Rata-rata error per prediksi
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(5, 150, 105, 0.3));
                        padding: 1.5rem;
                        border-radius: 15px;
                        text-align: center;
                        backdrop-filter: blur(10px);'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 1rem; 
                            color: #6ee7b7;
                            margin-bottom: 0.5rem;
                            font-weight: 700;'>
                     RMSE
                </div>
                <div class='neon-text' style='font-size: 3rem; 
                            font-weight: 900; 
                            color: #10b981;
                            margin: 1rem 0;'>
                    ${metrics['RMSE']:.2f}
                </div>
                <div style='background: rgba(16, 185, 129, 0.2);
                            padding: 0.5rem;
                            border-radius: 20px;
                            font-size: 0.75rem;
                            color: #6ee7b7;
                            font-weight: 700;'>
                    Ukuran error terjauh
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        with col5:
            st.markdown(f"""
            <div class='glowing-border' style='background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(37, 99, 235, 0.3));
                        padding: 1.5rem;
                        border-radius: 15px;
                        text-align: center;
                        backdrop-filter: blur(10px);'>
                <div style='font-family: "Rajdhani", sans-serif; 
                            font-size: 1rem; 
                            color: #93c5fd;
                            margin-bottom: 0.5rem;
                            font-weight: 700;'>
                     DIRECTIONAL ACC
                </div>
                <div class='neon-text' style='font-size: 3rem; 
                            font-weight: 900; 
                            color: #3b82f6;
                            margin: 1rem 0;'>
                    {metrics['Directional_Acc']:.1f}%
                </div>
                <div style='background: rgba(59, 130, 246, 0.2);
                            padding: 0.5rem;
                            border-radius: 20px;
                            font-size: 0.85rem;
                            color: #93c5fd;
                            font-weight: 700;'>
                     BAIK
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Actual vs Predicted - Line Plot + Scatter Plot
        st.markdown("<h3 class='neon-text'> HARGA AKTUAL VS HARGA PREDIKSI</h3>", unsafe_allow_html=True)
        test_data = results['test_data']
        
        col_plot1, col_plot2 = st.columns(2)
        
        with col_plot1:
            st.markdown("**Perbandingan Deret Waktu**")
            fig_line = go.Figure()
            fig_line.add_trace(go.Scatter(
                y=test_data['actual_prices'],
                mode='lines',
                name='Actual',
                line=dict(color='#3b82f6', width=2.5)
            ))
            fig_line.add_trace(go.Scatter(
                y=test_data['pred_prices'],
                mode='lines',
                name='Predicted',
                line=dict(color='#ef4444', width=2.5, dash='dash')
            ))
            fig_line.update_layout(
                height=400, 
                hovermode='x unified',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(title='Test Sample Index', gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(title='Price ($)', gridcolor='rgba(255,255,255,0.1)'),
                legend=dict(bgcolor='rgba(30,30,30,0.8)')
            )
            st.plotly_chart(fig_line, width='stretch')
        
        with col_plot2:
            st.markdown("**Diagram Sebar dengan Garis Tren Ideal**")
            fig_scatter = go.Figure()
            
            # Scatter points
            fig_scatter.add_trace(go.Scatter(
                x=test_data['actual_prices'],
                y=test_data['pred_prices'],
                mode='markers',
                name='Predictions',
                marker=dict(
                    color=test_data['pred_prices'],
                    colorscale='Viridis',
                    size=8,
                    showscale=True,
                    colorbar=dict(title='Predicted<br>Price')
                ),
                text=[f"Actual: ${a:.2f}<br>Pred: ${p:.2f}" for a, p in zip(test_data['actual_prices'], test_data['pred_prices'])],
                hovertemplate='%{text}<extra></extra>'
            ))
            
            # Ideal fit line (diagonal y=x)
            min_val = min(test_data['actual_prices'].min(), test_data['pred_prices'].min())
            max_val = max(test_data['actual_prices'].max(), test_data['pred_prices'].max())
            fig_scatter.add_trace(go.Scatter(
                x=[min_val, max_val],
                y=[min_val, max_val],
                mode='lines',
                name='Ideal Fit (y=x)',
                line=dict(color='black', width=2, dash='solid')
            ))
            
            fig_scatter.update_layout(
                height=400,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(title='Actual Price ($)', gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(title='Predicted Price ($)', gridcolor='rgba(255,255,255,0.1)'),
                legend=dict(bgcolor='rgba(30,30,30,0.8)')
            )
            st.plotly_chart(fig_scatter, width='stretch')
        
        # Residuals Plot and Error Distribution
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<h3 class='neon-text'> ANALISIS ERROR</h3>", unsafe_allow_html=True)
        
        # Calculate residuals (errors)
        residuals = test_data['actual_prices'] - test_data['pred_prices']
        
        col_err1, col_err2 = st.columns(2)
        
        with col_err1:
            st.markdown("**Plot Residu (Distribusi Temporal)**")
            fig_residuals = go.Figure()
            
            # Color based on error sign
            colors = ['#10b981' if r >= 0 else '#ef4444' for r in residuals]
            
            fig_residuals.add_trace(go.Scatter(
                y=residuals,
                mode='markers+lines',
                name='Residuals',
                marker=dict(color=colors, size=6),
                line=dict(color='#6b7280', width=1),
                hovertemplate='Error: $%{y:.2f}<extra></extra>'
            ))
            
            # Zero line
            fig_residuals.add_hline(y=0, line_dash="dash", line_color="white", line_width=2)
            
            fig_residuals.update_layout(
                height=400,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(title='Test Sample Index', gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(title='Error = Actual - Predicted ($)', gridcolor='rgba(255,255,255,0.1)'),
                showlegend=False
            )
            st.plotly_chart(fig_residuals, width='stretch')
        
        with col_err2:
            st.markdown("**Histogram Distribusi Kesalahan**")
            
            # Calculate statistics
            import scipy.stats as stats
            mean_err = np.mean(residuals)
            std_err = np.std(residuals)
            skewness = stats.skew(residuals)
            kurtosis = stats.kurtosis(residuals)
            
            fig_hist = go.Figure()
            
            # Histogram
            fig_hist.add_trace(go.Histogram(
                x=residuals,
                nbinsx=30,
                name='Error Distribution',
                marker=dict(color='#8b5cf6', line=dict(color='white', width=1)),
                opacity=0.7
            ))
            
            # Overlay normal curve
            x_range = np.linspace(residuals.min(), residuals.max(), 100)
            normal_curve = stats.norm.pdf(x_range, mean_err, std_err)
            # Scale to match histogram
            normal_curve = normal_curve * len(residuals) * (residuals.max() - residuals.min()) / 30
            
            fig_hist.add_trace(go.Scatter(
                x=x_range,
                y=normal_curve,
                mode='lines',
                name='Normal Distribution',
                line=dict(color='#f59e0b', width=3)
            ))
            
            # Add statistical annotations
            annotation_text = f"Mean: ${mean_err:.4f}<br>Std: ${std_err:.4f}<br>Skewness: {skewness:.4f}<br>Kurtosis: {kurtosis:.4f}"
            
            fig_hist.add_annotation(
                text=annotation_text,
                xref="paper", yref="paper",
                x=0.98, y=0.98,
                showarrow=False,
                bgcolor="rgba(30, 30, 30, 0.9)",
                bordercolor="white",
                borderwidth=1,
                font=dict(color='white', size=11),
                align='left',
                xanchor='right',
                yanchor='top'
            )
            
            fig_hist.update_layout(
                height=400,
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white'),
                xaxis=dict(title='Error ($)', gridcolor='rgba(255,255,255,0.1)'),
                yaxis=dict(title='Frequency', gridcolor='rgba(255,255,255,0.1)'),
                legend=dict(bgcolor='rgba(30,30,30,0.8)'),
                bargap=0.05
            )
            st.plotly_chart(fig_hist, width='stretch')
        
        # Feature Importance Visualization
        st.markdown("<br><h3 class='neon-text'> ANALISIS FITUR PENTING</h3>", unsafe_allow_html=True)
        
        model = results['model']
        feature_cols = results['feature_cols']
        
        # Get feature importance
        importance_dict = dict(zip(feature_cols, model.feature_importances_))
        
        # Check if all importances are zero, try alternative method
        if sum(importance_dict.values()) == 0:
            st.warning("Gain-based importance kosong. Gunakan weight-based importance.")
            # Manually calculate importance using weight
            from xgboost import Booster
            booster = model.get_booster()
            importance_dict = booster.get_score(importance_type='weight')
            # Convert feature names (f0, f1, f2...) to actual names
            feature_name_map = {f'f{i}': feature_cols[i] for i in range(len(feature_cols))}
            importance_dict = {feature_name_map.get(k, k): v for k, v in importance_dict.items()}
            # Add zero for features not in the dict
            for feat in feature_cols:
                if feat not in importance_dict:
                    importance_dict[feat] = 0.0
        
        sorted_importance = sorted(importance_dict.items(), key=lambda x: x[1], reverse=True)
        
        # Top 20 features
        top_n = 20
        top_features = sorted_importance[:top_n]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Horizontal bar chart
            fig_imp = go.Figure()
            fig_imp.add_trace(go.Bar(
                x=[f[1] for f in top_features],
                y=[f[0] for f in top_features],
                orientation='h',
                marker=dict(
                    color=[f[1] for f in top_features],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Importance<br>Score")
                ),
                text=[f"{f[1]:.4f}" for f in top_features],
                textposition='outside',
                hovertemplate='<b>%{y}</b><br>Score: %{x:.6f}<extra></extra>'
            ))
            
            fig_imp.update_layout(
                title=f"Top {top_n} Fitur penting",
                xaxis_title="Importance Score",
                yaxis_title="Feature Name",
                template="plotly_dark",
                height=600,
                yaxis=dict(autorange="reversed"),
                showlegend=False,
                margin=dict(l=150, r=50, t=50, b=50)
            )
            
            st.plotly_chart(fig_imp, width='stretch')
        
        with col2:
            st.markdown("###  Statistik Fitur")
            
            total_importance = sum([f[1] for f in sorted_importance])
            top_5_importance = sum([f[1] for f in sorted_importance[:5]])
            top_10_importance = sum([f[1] for f in sorted_importance[:10]])
            
            st.metric("Total Fitur", len(feature_cols))
            
            # Handle zero-division
            if total_importance > 0:
                top_5_pct = (top_5_importance/total_importance)*100
                top_10_pct = (top_10_importance/total_importance)*100
                st.metric("Top 5 Contribution", f"{top_5_pct:.1f}%")
                st.metric("Top 10 Contribution", f"{top_10_pct:.1f}%")
            else:
                st.metric("Top 5 Contribution", "N/A")
                st.metric("Top 10 Contribution", "N/A")
                st.warning("Fitur Penting belum dihitung. Retrain model diperlukan.")
            
            st.markdown("---")
            st.markdown("###  Top 5 Fitur")
            
            for i, (feat, score) in enumerate(sorted_importance[:5], 1):
                pct = (score / total_importance) * 100 if total_importance > 0 else 0
                st.markdown(f"""
                <div style='background: rgba(102, 126, 234, 0.1);
                            padding: 0.8rem;
                            border-radius: 8px;
                            margin-bottom: 0.5rem;
                            border-left: 3px solid #667eea;'>
                    <div style='font-size: 0.85rem; color: rgba(255,255,255,0.7);'>#{i}</div>
                    <div style='font-size: 1rem; font-weight: 700; color: white; margin: 0.3rem 0;'>{feat}</div>
                    <div style='font-size: 0.9rem; color: #667eea;'>{score:.6f} ({pct:.2f}%)</div>
                </div>
                """, unsafe_allow_html=True)
    
    # TAB 4: Future Forecast (renamed from tab3)
    with tab4:
        st.header(f" {forecast_hari}-Hari Perkiran Harga")
        
        future_preds = predict_future(
            df, 
            results['model'], 
            results['scaler'], 
            results['feature_cols'],
            forecast_hari
        )
        
        # Display predictions
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = go.Figure()
            
            # Historical
            recent = df.tail(30)
            fig.add_trace(go.Scatter(
                x=recent.index,
                y=recent['Close'],
                mode='lines',
                name='Historical',
                line=dict(color='#3b82f6', width=2)
            ))
            
            # Prediksi
            fig.add_trace(go.Scatter(
                x=future_preds['date'],
                y=future_preds['predicted_price'],
                mode='lines+markers',
                name='Forecast',
                line=dict(color='#f59e0b', width=2, dash='dash'),
                marker=dict(size=8)
            ))
            
            fig.update_layout(height=400, hovermode='x unified')
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            st.subheader(" Prediksi")
            for _, row in future_preds.iterrows():
                color = "#10b981" if row['predicted_change_pct'] > 0 else "#ef4444"
                st.markdown(f"""
                <div style='background-color: #1f2937; padding: 10px; border-radius: 5px; margin-bottom: 10px;'>
                    <p style='color: #9ca3af; font-size: 12px; margin: 0;'>{row['date'].strftime('%Y-%m-%d')}</p>
                    <p style='color: white; font-size: 20px; font-weight: bold; margin: 5px 0;'>${row['predicted_price']:.2f}</p>
                    <p style='color: {color}; font-size: 14px; margin: 0;'>{row['predicted_change_pct']:+.2f}%</p>
                </div>
                """, unsafe_allow_html=True)
    
    # TAB 5: Technical Analysis
    with tab5:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'> Analisis Teknikal</h2>", unsafe_allow_html=True)
        
        # Get signals
        df_with_features = engineer_features(df)
        signals = calculate_technical_signals(df_with_features)
        
        # Display signals
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h3 class='neon-text'> SINYAL TEKNIKAL</h3>", unsafe_allow_html=True)
            
            # Only iterate over signal tuples, not value fields
            signal_indicators = ['RSI', 'MACD', 'BB', 'MA']
            
            for indicator in signal_indicators:
                if indicator in signals:
                    action, desc, color = signals[indicator]
                    icon = "[+]" if action == "BUY" else ("[-]" if action == "SELL" else "[=]")
                    st.markdown(f"""
                    <div style='background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
                                padding: 1rem;
                                border-radius: 10px;
                                border: 1px solid rgba(255, 255, 255, 0.1);
                                margin-bottom: 1rem;'>
                        <div style='display: flex; justify-content: space-between; align-items: center;'>
                            <div>
                                <div style='font-size: 1.1rem; font-weight: 700; color: rgba(255, 255, 255, 0.9);'>
                                    {icon} {indicator}
                                </div>
                                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.6); margin-top: 0.3rem;'>
                                    {desc}
                                </div>
                            </div>
                            <div style='background: {color}; 
                                        padding: 0.5rem 1rem; 
                                        border-radius: 20px;
                                        font-weight: 700;
                                        font-size: 0.9rem;'>
                                {action}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("<h3 class='neon-text'> NILAI INDICATOR</h3>", unsafe_allow_html=True)
            
            # RSI
            rsi_val = signals['rsi_value']
            rsi_color = "#ef4444" if rsi_val > 70 else ("#10b981" if rsi_val < 30 else "#fbbf24")
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
                        padding: 1.5rem;
                        border-radius: 10px;
                        border: 1px solid rgba(255, 255, 255, 0.1);
                        margin-bottom: 1rem;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 0.5rem;'>
                    RSI (14)
                </div>
                <div style='font-size: 2.5rem; font-weight: 900; color: {rsi_color};'>
                    {rsi_val:.2f}
                </div>
                <div style='background: rgba(255, 255, 255, 0.1); 
                            border-radius: 10px; 
                            height: 10px; 
                            margin-top: 1rem;
                            position: relative;'>
                    <div style='background: {rsi_color};
                                width: {rsi_val}%;
                                height: 100%;
                                border-radius: 10px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # MACD
            macd_val = signals['macd_value']
            macd_color = "#10b981" if macd_val > 0 else "#ef4444"
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
                        padding: 1.5rem;
                        border-radius: 10px;
                        border: 1px solid rgba(255, 255, 255, 0.1);
                        margin-bottom: 1rem;'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 0.5rem;'>
                    MACD
                </div>
                <div style='font-size: 2.5rem; font-weight: 900; color: {macd_color};'>
                    {macd_val:.4f}
                </div>
                <div style='font-size: 0.8rem; color: rgba(255, 255, 255, 0.5); margin-top: 0.5rem;'>
                    {'Bullish' if macd_val > 0 else 'Bearish'} Momentum
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Bollinger Band Position
            bb_val = signals['bb_value']
            bb_color = "#10b981" if bb_val < 0.3 else ("#ef4444" if bb_val > 0.7 else "#fbbf24")
            st.markdown(f"""
            <div style='background: linear-gradient(135deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0.02));
                        padding: 1.5rem;
                        border-radius: 10px;
                        border: 1px solid rgba(255, 255, 255, 0.1);'>
                <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7); margin-bottom: 0.5rem;'>
                    Bollinger Band Position
                </div>
                <div style='font-size: 2.5rem; font-weight: 900; color: {bb_color};'>
                    {bb_val:.2%}
                </div>
                <div style='background: rgba(255, 255, 255, 0.1); 
                            border-radius: 10px; 
                            height: 10px; 
                            margin-top: 1rem;
                            position: relative;'>
                    <div style='background: {bb_color};
                                width: {bb_val*100}%;
                                height: 100%;
                                border-radius: 10px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Technical indicators chart with TOGGLES
        st.markdown("<h3 class='neon-text'> Grafik Indikator Teknikal</h3>", unsafe_allow_html=True)
        
        # Toggle checkboxes untuk setiap indikator
    #    st.markdown("**Pilih Indikator untuk Ditampilkan:**")
        col_t1, col_t2, col_t3, col_t4, col_t5 = st.columns(5)
        with col_t1:
            show_ma = st.checkbox("Moving Averages", value=True, key="tab5_ma")
        with col_t2:
            show_rsi = st.checkbox("RSI", value=True, key="tab5_rsi")
        with col_t3:
            show_macd = st.checkbox("MACD", value=True, key="tab5_macd")
        with col_t4:
            show_bb = st.checkbox("Bollinger Bands", value=True, key="tab5_bb")
        with col_t5:
            show_volume = st.checkbox("Volume", value=True, key="tab5_vol")
        
        recent_data = df_with_features.tail(90)
        
        # Count active panels
        active_panels = sum([show_ma, show_rsi, show_macd, show_bb, show_volume])
        
        if active_panels == 0:
            st.warning("[!] Pilih minimal satu indikator untuk ditampilkan")
        else:
            # Dynamic panel configuration
            panel_config = []
            panel_titles = []
            row_heights = []
            
            if show_ma:
                panel_config.append('ma')
                panel_titles.append('Harga & Moving Averages (SMA 5, 10, 20, 50 + EMA)')
                row_heights.append(0.35)
            if show_rsi:
                panel_config.append('rsi')
                panel_titles.append('RSI (Relative Strength Index)')
                row_heights.append(0.15)
            if show_macd:
                panel_config.append('macd')
                panel_titles.append('MACD (Moving Average Convergence Divergence)')
                row_heights.append(0.15)
            if show_bb:
                panel_config.append('bb')
                panel_titles.append('Bollinger Bands')
                row_heights.append(0.20)
            if show_volume:
                panel_config.append('volume')
                panel_titles.append('Volume Analysis')
                row_heights.append(0.15)
            
            # Normalize row heights
            total_height = sum(row_heights)
            row_heights = [h/total_height for h in row_heights]
            
            fig = make_subplots(
                rows=active_panels, cols=1,
                shared_xaxes=True,
                vertical_spacing=0.03,
                subplot_titles=panel_titles,
                row_heights=row_heights
            )
            
            current_row = 1
            
            # Panel 1: Harga + Moving Averages (if enabled)
            if show_ma:
                fig.add_trace(go.Candlestick(
                    x=recent_data.index,
                    open=recent_data['Open'],
                    high=recent_data['High'],
                    low=recent_data['Low'],
                    close=recent_data['Close'],
                    name='Harga',
                    showlegend=True
                ), row=current_row, col=1)
                
                # SMA 5, 10, 20, 50
                sma_colors = {'SMA_5': '#10b981', 'SMA_10': '#f59e0b', 'SMA_20': '#ef4444', 'SMA_50': '#8b5cf6'}
                for sma, color in sma_colors.items():
                    if sma in recent_data.columns:
                        fig.add_trace(go.Scatter(
                            x=recent_data.index, 
                            y=recent_data[sma],
                            name=sma.replace('_', ' '),
                            line=dict(color=color, width=1.5),
                            showlegend=True
                        ), row=current_row, col=1)
                
                # EMA
                ema_colors = {'EMA_5': '#06b6d4', 'EMA_10': '#ec4899', 'EMA_20': '#a855f7'}
                for ema, color in ema_colors.items():
                    if ema in recent_data.columns:
                        fig.add_trace(go.Scatter(
                            x=recent_data.index, 
                            y=recent_data[ema],
                            name=ema.replace('_', ' '),
                            line=dict(color=color, width=1.5, dash='dash'),
                            showlegend=True
                        ), row=current_row, col=1)
                
                current_row += 1
            
            # Panel 2: RSI (if enabled)
            if show_rsi:
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['RSI'],
                    name='RSI',
                    line=dict(color='#8b5cf6', width=2.5),
                    fill='tozeroy',
                    fillcolor='rgba(139, 92, 246, 0.15)',
                    showlegend=True
                ), row=current_row, col=1)
                
                fig.add_hline(y=70, line_dash="dash", line_color="#ef4444", line_width=1.5,
                             annotation_text="Overbought (70)", annotation_position="right",
                             row=current_row, col=1)
                fig.add_hline(y=30, line_dash="dash", line_color="#10b981", line_width=1.5,
                             annotation_text="Oversold (30)", annotation_position="right",
                             row=current_row, col=1)
                fig.add_hline(y=50, line_dash="dot", line_color="#6b7280", line_width=1,
                             row=current_row, col=1)
                
                current_row += 1
            
            # Panel 3: MACD (if enabled)
            if show_macd:
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['MACD'],
                    name='MACD Line',
                    line=dict(color='#3b82f6', width=2.5),
                    showlegend=True
                ), row=current_row, col=1)
                
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['MACD_Signal'],
                    name='Signal Line',
                    line=dict(color='#f59e0b', width=2.5),
                    showlegend=True
                ), row=current_row, col=1)
                
                # MACD Histogram
                colors = ['#10b981' if val >= 0 else '#ef4444' for val in recent_data['MACD_Histogram']]
                fig.add_trace(go.Bar(
                    x=recent_data.index,
                    y=recent_data['MACD_Histogram'],
                    name='MACD Histogram',
                    marker_color=colors,
                    opacity=0.6,
                    showlegend=True
                ), row=current_row, col=1)
                
                fig.add_hline(y=0, line_color="#6b7280", line_width=1, row=current_row, col=1)
                
                current_row += 1
            
            # Panel 4: Bollinger Bands with SHADED REGION (if enabled)
            if show_bb:
                # Upper band
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['BB_Upper_20'],
                    name='BB Upper',
                    line=dict(color='#ef4444', width=1.5, dash='dash'),
                    showlegend=True
                ), row=current_row, col=1)
                
                # Middle band (SMA 20)
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['SMA_20'],
                    name='BB Middle (SMA 20)',
                    line=dict(color='#f59e0b', width=1.5),
                    showlegend=True
                ), row=current_row, col=1)
                
                # Lower band with SHADED FILL
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['BB_Lower_20'],
                    name='BB Lower',
                    line=dict(color='#10b981', width=1.5, dash='dash'),
                    fill='tonexty',  # Fill to previous trace (upper band)
                    fillcolor='rgba(102, 126, 234, 0.2)',
                    showlegend=True
                ), row=current_row, col=1)
                
                # Close price on BB panel
                fig.add_trace(go.Scatter(
                    x=recent_data.index,
                    y=recent_data['Close'],
                    name='Close Price',
                    line=dict(color='#3b82f6', width=2.5),
                    showlegend=True
                ), row=current_row, col=1)
                
                current_row += 1
            
            # Panel 5: Volume Analysis (if enabled)
            if show_volume:
                # Volume bars with color based on price movement
                volume_colors = ['#10b981' if recent_data['Close'].iloc[i] >= recent_data['Open'].iloc[i] 
                                else '#ef4444' for i in range(len(recent_data))]
                
                fig.add_trace(go.Bar(
                    x=recent_data.index,
                    y=recent_data['Volume'],
                    name='Volume',
                    marker_color=volume_colors,
                    opacity=0.7,
                    showlegend=True
                ), row=current_row, col=1)
                
                # Volume moving average
                if 'Volume_SMA_20' in recent_data.columns:
                    fig.add_trace(go.Scatter(
                        x=recent_data.index,
                        y=recent_data['Volume_SMA_20'],
                        name='Volume SMA 20',
                        line=dict(color='#f59e0b', width=2.5),
                        showlegend=True
                    ), row=current_row, col=1)
            
            # Update layout
            total_height = 200 + (active_panels * 180)
            fig.update_layout(
                height=total_height,
                showlegend=True,
                hovermode='x unified',
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='white', family='Rajdhani'),
                legend=dict(
                    bgcolor='rgba(30, 30, 30, 0.9)',
                    bordercolor='rgba(255, 255, 255, 0.2)',
                    borderwidth=1
                ),
                margin=dict(l=50, r=50, t=80, b=50)
            )
            
            fig.update_xaxes(showgrid=True, gridwidth=0.5, gridcolor='rgba(255,255,255,0.1)')
            fig.update_yaxes(showgrid=True, gridwidth=0.5, gridcolor='rgba(255,255,255,0.1)')
            
            st.plotly_chart(fig, width='stretch')
        
        # ATR & Volatility Measures Panel
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<h3 class='neon-text'> VOLATILITY MEASURES (ATR)</h3>", unsafe_allow_html=True)
        
        vol_col1, vol_col2, vol_col3, vol_col4 = st.columns(4)
        
        latest = recent_data.iloc[-1]
        with vol_col1:
            atr_value = latest.get('ATR', 0)
            st.markdown(f"""
            <div class='metric-card'>
                <div style='font-size: 0.9rem; color: rgba(255,255,255,0.7);'>ATR (14)</div>
                <div style='font-size: 1.8rem; font-weight: 900; color: #8b5cf6;'>{atr_value:.4f}</div>
                <div style='font-size: 0.8rem; color: rgba(255,255,255,0.6);'>Average True Range</div>
            </div>
            """, unsafe_allow_html=True)
        
        with vol_col2:
            vol_5d = latest.get('Volatility_5d', 0) * 100
            st.markdown(f"""
            <div class='metric-card'>
                <div style='font-size: 0.9rem; color: rgba(255,255,255,0.7);'>Volatility 5D</div>
                <div style='font-size: 1.8rem; font-weight: 900; color: #f59e0b;'>{vol_5d:.2f}%</div>
                <div style='font-size: 0.8rem; color: rgba(255,255,255,0.6);'>5-Day Volatility</div>
            </div>
            """, unsafe_allow_html=True)
        
        with vol_col3:
            vol_20d = latest.get('Volatility_20d', 0) * 100
            st.markdown(f"""
            <div class='metric-card'>
                <div style='font-size: 0.9rem; color: rgba(255,255,255,0.7);'>Volatility 20D</div>
                <div style='font-size: 1.8rem; font-weight: 900; color: #ef4444;'>{vol_20d:.2f}%</div>
                <div style='font-size: 0.8rem; color: rgba(255,255,255,0.6);'>20-Day Volatility</div>
            </div>
            """, unsafe_allow_html=True)
        
        with vol_col4:
            bb_width = latest.get('BB_Width', 0) * 100
            st.markdown(f"""
            <div class='metric-card'>
                <div style='font-size: 0.9rem; color: rgba(255,255,255,0.7);'>BB Width</div>
                <div style='font-size: 1.8rem; font-weight: 900; color: #10b981;'>{bb_width:.2f}%</div>
                <div style='font-size: 0.8rem; color: rgba(255,255,255,0.6);'>Bollinger Band Width</div>
            </div>
            """, unsafe_allow_html=True)
    
    # TAB 6: Investment Calculator (renamed from tab4)
    with tab6:
        st.header(" Kalkulator Investasi")
        
        col1, col2 = st.columns(2)
        
        with col1:
            investment_amount = st.number_input("Jumlah Investasi ($)", 1000, 1000000, 10000, 1000)
            shares = investment_amount / latest_price
            st.info(f" Saham yang dibeli: **{shares:.2f}**")
        
        with col2:
            target_hari = st.slider("Investment Horizon (hari)", 1, 30, 7)
        
        # Hitung future value
        future_pred = predict_future(df, results['model'], results['scaler'], results['feature_cols'], target_hari)
        future_price = future_pred.iloc[-1]['predicted_price']
        future_value = shares * future_price
        profit = future_value - investment_amount
        roi = (profit / investment_amount) * 100
        
        st.markdown("###  Proyeksi Hasil")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Nilai Saat Ini", f"${investment_amount:,.2f}")
        
        with col2:
            st.metric("Projected Nilai", f"${future_value:,.2f}", f"{roi:+.2f}%")
        
        with col3:
            profit_color = "green" if profit > 0 else "red"
            st.metric("Untung/Rugi", f"${profit:,.2f}", delta_color="normal" if profit > 0 else "inverse")
        
        # Recommendation
        st.markdown("###  Rekomendasi Investasi")
        
        if roi > 5:
            st.success(f"""
            **STRONG BUY**  
            Projected ROI: **{roi:.2f}%** in {target_hari} hari  
            Expected profit: **${profit:,.2f}**  
            Model confidence: **{results['metrics']['R2']*100:.1f}%**
            """)
        elif roi > 0:
            st.info(f"""
             **BUY**  
            Projected ROI: **{roi:.2f}%** in {target_hari} hari  
            Expected profit: **${profit:,.2f}**  
            Model confidence: **{results['metrics']['R2']*100:.1f}%**
            """)
        elif roi > -3:
            st.warning(f"""
            [!] **HOLD**  
            Projected ROI: **{roi:.2f}%** in {target_hari} hari  
            Expected change: **${profit:,.2f}**  
            Consider waiting for better entry point.
            """)
        else:
            st.error(f"""
            **AVOID**  
            Projected ROI: **{roi:.2f}%** in {target_hari} hari  
            Expected loss: **${profit:,.2f}**  
            Not recommended at this time.
            """)
    
    # TAB 7: News & Sentiment Analysis
    with tab7:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'> ANALISIS BERITA & SENTIMEN</h2>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(139, 92, 246, 0.1), rgba(124, 58, 237, 0.1));
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(139, 92, 246, 0.3);
                    margin-bottom: 1.5rem;'>
            <p style='margin: 0; color: rgba(255, 255, 255, 0.8);'>
                 Analisis non-teknikal berdasarkan berita terkini RTX Corporation dari NewsAPI.
                Sentimen dihitung menggunakan VADER (Valence Aware Dictionary and sEntiment Reasoner).
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Fetch news
        with st.spinner(' Mengambil berita terbaru...'):
            news_df = get_stock_news("RTX", limit=15)
        
        # Debug: tampilkan raw data jika ada masalah
        if st.checkbox(" Debug Mode (Tampilkan Data Mentah)", value=False):
            if not news_df.empty:
                st.write("Data berita yang diterima:")
                st.dataframe(news_df)
            else:
                st.warning("Tidak ada data berita")
                # Tampilkan alasan error terakhir dari NewsAPI (jika ada)
                last_err = st.session_state.get("newsapi_last_error_detail")
                if last_err:
                    st.write("Detail error terakhir (NewsAPI):")
                    st.code(last_err)
                # Try to get raw news data
                try:
                    stock = yf.Ticker("RTX")
                    raw_news = stock.news
                    st.write(f"Jumlah berita dari API: {len(raw_news) if raw_news else 0}")
                    if raw_news and len(raw_news) > 0:
                        st.write("Sample berita pertama:")
                        st.json(raw_news[0])
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        if not news_df.empty:
            # Analyze sentiment for each news
            news_df['sentiment_data'] = news_df['title'].apply(analyze_sentiment)
            news_df['sentiment'] = news_df['sentiment_data'].apply(lambda x: x['sentiment'])
            news_df['score'] = news_df['sentiment_data'].apply(lambda x: x['score'])
            news_df['color'] = news_df['sentiment_data'].apply(lambda x: x['color'])
            news_df['icon'] = news_df['sentiment_data'].apply(lambda x: x['icon'])
            
            # Summary metrics
            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2, col3, col4 = st.columns(4)
            
            total_news = len(news_df)
            positive_count = len(news_df[news_df['sentiment'] == 'Positif'])
            negative_count = len(news_df[news_df['sentiment'] == 'Negatif'])
            neutral_count = len(news_df[news_df['sentiment'] == 'Netral'])
            avg_sentiment = news_df['score'].mean()
            
            with col1:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(37, 99, 235, 0.2));
                            padding: 1rem;
                            border-radius: 10px;
                            border: 1px solid rgba(59, 130, 246, 0.3);
                            text-align: center;'>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Total Berita</div>
                    <div style='font-size: 2rem; font-weight: 700; color: #60a5fa; margin-top: 0.5rem;'>
                        {total_news}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(5, 150, 105, 0.2));
                            padding: 1rem;
                            border-radius: 10px;
                            border: 1px solid rgba(16, 185, 129, 0.3);
                            text-align: center;'>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Berita Positif</div>
                    <div style='font-size: 2rem; font-weight: 700; color: #10b981; margin-top: 0.5rem;'>
                        {positive_count}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(239, 68, 68, 0.2), rgba(220, 38, 38, 0.2));
                            padding: 1rem;
                            border-radius: 10px;
                            border: 1px solid rgba(239, 68, 68, 0.3);
                            text-align: center;'>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Berita Negatif</div>
                    <div style='font-size: 2rem; font-weight: 700; color: #ef4444; margin-top: 0.5rem;'>
                        {negative_count}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                avg_color = '#10b981' if avg_sentiment > 0.05 else '#ef4444' if avg_sentiment < -0.05 else '#6b7280'
                avg_icon = '[+]' if avg_sentiment > 0.05 else '[-]' if avg_sentiment < -0.05 else '->'
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, rgba(107, 114, 128, 0.2), rgba(75, 85, 99, 0.2));
                            padding: 1rem;
                            border-radius: 10px;
                            border: 1px solid rgba(107, 114, 128, 0.3);
                            text-align: center;'>
                    <div style='font-size: 0.9rem; color: rgba(255, 255, 255, 0.7);'>Sentimen Rata-rata</div>
                    <div style='font-size: 2rem; font-weight: 700; color: {avg_color}; margin-top: 0.5rem;'>
                        {avg_icon} {avg_sentiment:.3f}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Sentiment distribution pie chart
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("###  Distribusi Sentimen")
                fig_pie = go.Figure(data=[go.Pie(
                    labels=['Positif', 'Negatif', 'Netral'],
                    values=[positive_count, negative_count, neutral_count],
                    marker=dict(colors=['#10b981', '#ef4444', '#6b7280']),
                    hole=0.4,
                    textinfo='label+percent',
                    textfont=dict(size=14, color='white')
                )])
                fig_pie.update_layout(
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    showlegend=True,
                    legend=dict(
                        orientation="h",
                        yanchor="bottom",
                        y=-0.2,
                        xanchor="center",
                        x=0.5
                    )
                )
                st.plotly_chart(fig_pie, width='stretch')
            
            with col2:
                st.markdown("###  Skor Sentimen Historis")
                news_df_sorted = news_df.sort_values('published')
                fig_line = go.Figure()
                fig_line.add_trace(go.Scatter(
                    x=news_df_sorted['published'],
                    y=news_df_sorted['score'],
                    mode='lines+markers',
                    name='Skor Sentimen',
                    line=dict(color='#60a5fa', width=2),
                    marker=dict(size=8, color=news_df_sorted['color'])
                ))
                fig_line.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="Netral")
                fig_line.update_layout(
                    height=350,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    xaxis=dict(
                        title="Waktu Publikasi",
                        gridcolor='rgba(255,255,255,0.1)'
                    ),
                    yaxis=dict(
                        title="Skor Sentimen",
                        gridcolor='rgba(255,255,255,0.1)',
                        range=[-1, 1]
                    ),
                    hovermode='x unified'
                )
                st.plotly_chart(fig_line, width='stretch')
            
            # News list
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("###  Berita Terbaru dengan Analisis Sentimen")
            
            # Show progress bar for translation
            if 'summary' in news_df.columns and not news_df['summary'].isna().all():
                st.info(" Menerjemahkan berita ke bahasa Indonesia... Mohon tunggu sebentar.")
                progress_bar = st.progress(0)
                total_news = len(news_df)
            
            for idx, row in news_df.iterrows():
                # Update progress
                if 'summary' in news_df.columns and not news_df['summary'].isna().all():
                    progress_bar.progress((idx + 1) / total_news)
                
                impact_title, impact_desc = get_sentiment_impact(row['score'])
                
                # Translate title
                title_id = translate_to_indonesian(row['title'])
                
                # Get summary if available and translate
                summary_id = ""
                highlight = ""
                if 'summary' in row and row['summary'] and pd.notna(row['summary']):
                    summary_id = translate_to_indonesian(row['summary'])
                    # Create highlight (first 2 sentences)
                    sentences = summary_id.split('. ')
                    if len(sentences) >= 2:
                        highlight = '. '.join(sentences[:2]) + '.'
                    elif len(sentences) == 1:
                        highlight = sentences[0]
                    else:
                        highlight = summary_id[:200] + '...' if len(summary_id) > 200 else summary_id
                
                # Create news container
                with st.container():
                    # Create columns for layout
                    col1, col2 = st.columns([4, 1])
                    
                    with col1:
                        st.markdown(f"### {row['icon']} {title_id}")
                    
                    with col2:
                        if row['sentiment'] == 'Positif':
                            st.success(row['sentiment'])
                        elif row['sentiment'] == 'Negatif':
                            st.error(row['sentiment'])
                        else:
                            st.info(row['sentiment'])
                    
                    # Metadata row
                    st.caption(f"📅 {row['published'].strftime('%d %b %Y, %H:%M')} | 📰 {row['publisher']} | 📊 Skor: {row['score']:.3f} | {impact_title}")
                    
                    # Show summary/description
                    if highlight:
                        st.markdown(f"""
                        <div style='background: rgba(59, 130, 246, 0.1);
                                    padding: 1rem;
                                    border-radius: 8px;
                                    border-left: 3px solid {row['color']};
                                    margin: 0.5rem 0;'>
                            <p style='margin: 0; color: rgba(255, 255, 255, 0.9); line-height: 1.6;'>
                                {highlight}
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Show full summary in expander + link
                    if summary_id:
                        with st.expander("📖 Baca Selengkapnya"):
                            st.write(summary_id)
                            st.markdown("---")
                            st.markdown(f"🔗 **[Buka Artikel Asli di {row['publisher']}]({row['link']})** ↗️")
                    else:
                        # Jika tidak ada summary, tampilkan link langsung
                        st.markdown(f"🔗 **[Baca Artikel Lengkap di {row['publisher']}]({row['link']})** ↗️")
                    
                    st.markdown("---")
            
            # Clear progress bar
            if 'summary' in news_df.columns and not news_df['summary'].isna().all():
                progress_bar.empty()
            
            # Overall sentiment analysis
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("###  Interpretasi Sentimen Berita")
            
            if avg_sentiment >= 0.3:
                st.success(f"""
                **SENTIMEN SANGAT POSITIF**  
                Skor rata-rata: **{avg_sentiment:.3f}**  
                
                Berita-berita terkini cenderung sangat positif terhadap RTX Corporation. 
                Ini bisa mengindikasikan:
                - Kinerja perusahaan yang baik
                - Pengumuman kontrak/kemitraan baru
                - Outlook positif dari analis
                
                [!] **Catatan**: Sentimen positif tidak selalu menjamin kenaikan harga saham. 
                Kombinasikan dengan analisis teknikal untuk keputusan investasi yang lebih baik.
                """)
            elif avg_sentiment >= 0.05:
                st.info(f"""
                 **SENTIMEN POSITIF**  
                Skor rata-rata: **{avg_sentiment:.3f}**  
                
                Berita-berita terkini cenderung positif terhadap RTX Corporation.
                Sentimen moderat ini menunjukkan kondisi yang relatif baik.
                
                 **Saran**: Perhatikan perkembangan berita dan validasi dengan indikator teknikal.
                """)
            elif avg_sentiment <= -0.3:
                st.error(f"""
                **SENTIMEN SANGAT NEGATIF**  
                Skor rata-rata: **{avg_sentiment:.3f}**  
                
                Berita-berita terkini cenderung sangat negatif terhadap RTX Corporation.
                Ini bisa mengindikasikan:
                - Masalah operasional atau finansial
                - Kontroversi atau investigasi
                - Penurunan proyeksi pendapatan
                
                [!] **Peringatan**: Pertimbangkan untuk menunggu sentimen membaik sebelum berinvestasi.
                """)
            elif avg_sentiment <= -0.05:
                st.warning(f"""
                 **SENTIMEN NEGATIF**  
                Skor rata-rata: **{avg_sentiment:.3f}**  
                
                Berita-berita terkini cenderung negatif terhadap RTX Corporation.
                Sentimen negatif moderat memerlukan perhatian.
                
                 **Saran**: Monitor perkembangan berita dan gunakan stop-loss jika sudah memiliki posisi.
                """)
            else:
                st.info(f"""
                 **SENTIMEN NETRAL**  
                Skor rata-rata: **{avg_sentiment:.3f}**  
                
                Berita-berita terkini cenderung netral terhadap RTX Corporation.
                Tidak ada sinyal kuat dari aspek berita saat ini.
                
                 **Saran**: Fokus pada analisis teknikal dan fundamental untuk keputusan investasi.
                """)
            
        else:
            st.warning("[!] Tidak dapat mengambil berita saat ini. Silakan coba lagi nanti.")
            last_err = st.session_state.get("newsapi_last_error_detail")
            if last_err:
                st.caption("Detail error terakhir (NewsAPI):")
                st.code(last_err)

    # TAB 8: Hybrid Dataset & Hybrid Model
    with tab8:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'> HYBRID DATASET: TEKNIKAL + NON-TEKNIKAL</h2>", unsafe_allow_html=True)

        st.markdown("""
        <div style='background: linear-gradient(135deg, rgba(16, 185, 129, 0.12), rgba(59, 130, 246, 0.12));
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(16, 185, 129, 0.3);
                    margin-bottom: 1.5rem;'>
            <p style='margin: 0; color: rgba(255, 255, 255, 0.9); line-height: 1.6;'>
                Tab ini membangun dataset gabungan dari fitur teknikal dan berita historis.
                Alurnya: berita diolah dulu dengan VADER per judul, lalu diringkas per tanggal,
                kemudian digabung dengan data harga pada tanggal yang sama.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style='background: rgba(245, 158, 11, 0.10);
                    padding: 1rem;
                    border-radius: 10px;
                    border: 1px solid rgba(245, 158, 11, 0.35);
                    margin-bottom: 1rem;'>
            <p style='margin: 0; color: rgba(255, 255, 255, 0.9); line-height: 1.6;'>
                Jika data harga dimulai dari 1962, berita historis tidak akan tersedia sepanjang rentang itu.
                Karena itu tab ini memakai jendela berita terbatas dari NewsAPI, lalu menyediakan dua mode:
                overlap only untuk periode yang punya berita, atau full history dengan nilai netral untuk periode tanpa berita.
            </p>
        </div>
        """, unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            news_history_days = 30
            st.markdown("**Jendela berita historis (hari)**")
            st.code("30", language=None)
            st.caption("Hybrid training dikunci pada 14 hari. Hari tanpa berita otomatis dinetralkan menjadi 0.")
        with col_b:
            hybrid_mode = st.radio(
                "Mode dataset hybrid",
                ["Overlap only (recommended)", "Full history with neutral fill"],
                index=0,
                help="Overlap only memakai baris yang benar-benar punya berita. Full history mempertahankan seluruh data harga dan mengisi periode tanpa berita dengan nilai netral."
            )

        if hybrid_mode == "Overlap only (recommended)":
            st.info("Mode ini paling layak untuk analisis hybrid karena hanya memakai tanggal yang benar-benar punya berita historis.")
        else:
            st.warning("Mode full history cocok jika Anda ingin tetap memakai rentang harga 1962-2026, tetapi sebagian besar tanggal lama akan berisi nilai netral karena berita tidak tersedia.")

        st.caption("Catatan: untuk hybrid training, sistem hanya menarik berita pada 14 hari terakhir dari rentang historis yang dipilih, lalu mengisi hari tanpa berita dengan nilai netral agar dataset tetap konsisten.")

        if st.button("Bangun Dataset Hybrid dan Latih Model", type="primary", width='stretch'):
            with st.spinner("Membangun dataset hybrid dan melatih model..."):
                hybrid_results = train_hybrid_model(
                    df,
                    freeze_end_date=freeze_end_date,
                    news_history_days=news_history_days,
                    overlap_only=(hybrid_mode == "Overlap only (recommended)"),
                    feature_selection_enabled=False,
                    feature_selection_top_n=20,
                )

            if hybrid_results is None:
                st.error("Model hybrid gagal dibangun. Coba kurangi jendela berita atau gunakan mode full history.")
            else:
                st.session_state["hybrid_results"] = hybrid_results

        hybrid_results = st.session_state.get("hybrid_results")
        if hybrid_results:
            hybrid_meta = hybrid_results.get('hybrid_meta', {})
            hybrid_df = hybrid_results['df']
            hybrid_metrics = hybrid_results['metrics']
            hybrid_feature_cols = hybrid_results['feature_cols']

            benchmark_df = hybrid_df.tail(14).copy()

            st.success(
                f"Hybrid dataset siap: {len(hybrid_df):,} baris, {len(hybrid_feature_cols)} fitur, "
                f"{hybrid_meta.get('news_rows_raw', 0):,} berita mentah, "
                f"{hybrid_meta.get('news_rows_daily', 0):,} agregasi harian."
            )

            st.caption(
                f"Rentang berita yang dicoba: {pd.to_datetime(hybrid_meta.get('news_start')).strftime('%Y-%m-%d')} s.d. {pd.to_datetime(hybrid_meta.get('news_end')).strftime('%Y-%m-%d')}"
            )

            col_m1, col_m2, col_m3, col_m4 = st.columns(4)
            with col_m1:
                st.metric("Hybrid MAPE", f"{hybrid_metrics['MAPE']:.2f}%")
            with col_m2:
                st.metric("Hybrid R²", f"{hybrid_metrics['R2']:.4f}")
            with col_m3:
                st.metric("Hybrid MAE", f"${hybrid_metrics['MAE']:.2f}")
            with col_m4:
                st.metric("Directional Acc", f"{hybrid_metrics['Directional_Acc']:.1f}%")

            st.markdown("### Struktur Dataset Hybrid")
            st.caption(
                "Bagian ini dipakai sebagai benchmark historis sebelum melihat Prediksi Hybrid Live. Yang ditampilkan adalah 14 baris terakhir sebagai gambaran struktur input sebelum prediksi live dijalankan."
            )
            if hybrid_meta.get('news_rows_raw', 0) == 0:
                st.warning(
                    "Berita historis tidak berhasil diambil untuk rentang ini, sehingga kolom berita pada benchmark historis bernilai nol. Prediksi Hybrid Live tetap bisa memakai 100 berita terbaru saat tombol dijalankan."
                )
            preview_cols = [
                'Date', 'Close', 'SMA_5', 'RSI', 'MACD', 'News_Count',
                'News_Sentiment_Avg', 'News_Bullish_Ratio', 'News_Has_News', 'Target_PctChange'
            ]
            available_preview_cols = [col for col in preview_cols if col in benchmark_df.columns]
            preview_df = benchmark_df[available_preview_cols].copy()
            if 'Date' in preview_df.columns:
                preview_df['Date'] = pd.to_datetime(preview_df['Date']).dt.strftime('%Y-%m-%d')

            st.markdown(
                """
                <style>
                .hybrid-preview-wrap {
                    background: #ffffff;
                    border: 1px solid rgba(15, 23, 42, 0.15);
                    border-radius: 14px;
                    overflow: hidden;
                    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.18);
                    margin-top: 0.75rem;
                }
                .hybrid-preview-table {
                    width: 100%;
                    border-collapse: collapse;
                    color: #0f172a;
                    font-size: 0.92rem;
                }
                .hybrid-preview-table thead th {
                    position: sticky;
                    top: 0;
                    background: #1e293b;
                    color: #ffffff;
                    text-align: left;
                    padding: 0.8rem 0.75rem;
                    border-bottom: 1px solid #334155;
                    white-space: nowrap;
                }
                .hybrid-preview-table tbody td {
                    padding: 0.7rem 0.75rem;
                    border-bottom: 1px solid #e2e8f0;
                    color: #0f172a !important;
                    background: #ffffff;
                    white-space: nowrap;
                }
                .hybrid-preview-table tbody tr:nth-child(even) td {
                    background: #f8fafc;
                }
                .hybrid-preview-table tbody tr:hover td {
                    background: #e0f2fe;
                }
                </style>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(
                f"<div class='hybrid-preview-wrap'>{preview_df.to_html(index=False, escape=False, classes='hybrid-preview-table')}</div>",
                unsafe_allow_html=True,
            )

            st.markdown("### Feature Importance Model Hybrid")
            hybrid_model = hybrid_results['model']
            importance_dict = dict(zip(hybrid_feature_cols, hybrid_model.feature_importances_))
            sorted_importance = sorted(importance_dict.items(), key=lambda x: x[1], reverse=True)
            top_hybrid = sorted_importance[:15]

            fig_hybrid = go.Figure()
            fig_hybrid.add_trace(go.Bar(
                x=[item[1] for item in top_hybrid],
                y=[item[0] for item in top_hybrid],
                orientation='h',
                marker=dict(
                    color=[item[1] for item in top_hybrid],
                    colorscale='Viridis',
                    showscale=True
                ),
                text=[f"{item[1]:.4f}" for item in top_hybrid],
                textposition='outside'
            ))
            fig_hybrid.update_layout(
                title="Top 15 Fitur Hybrid",
                template="plotly_dark",
                height=550,
                yaxis=dict(autorange="reversed"),
                margin=dict(l=160, r=40, t=60, b=40)
            )
            st.plotly_chart(fig_hybrid, width='stretch')

            st.markdown("### Catatan Implementasi")
            st.info(
                "Berita diolah dengan VADER. Skor sentimen per artikel dihitung lebih dulu, "
                "lalu nilai harian itu yang digabungkan dengan fitur teknikal. Untuk periode sangat lama seperti 1962, "
                "NewsAPI umumnya tidak menyediakan cakupan penuh, jadi full history memakai neutral fill atau Anda bisa fokus ke overlap period."
            )

            st.markdown("---")
            st.markdown("### Prediksi Hybrid Live (7 Hari ke Depan)")
            st.caption(
                "Prediksi ini memakai model hybrid yang baru dilatih pada Tab 8, lalu menggabungkan fitur teknikal terakhir dengan sentimen berita live dari hari ini."
            )

            if "hybrid_live_prediction" not in st.session_state:
                st.session_state["hybrid_live_prediction"] = None

            if st.button("Jalankan Prediksi Hybrid", type="primary", key="run_hybrid_live_prediction"):
                with st.spinner("Mengambil berita live dan menyusun proyeksi hybrid..."):
                    try:
                        # KODE BARU: Potong paksa 40 baris agar konsisten dengan PoC Model
                        hybrid_live_technical_df = engineer_features(df).copy().dropna().tail(40)
                    except Exception as exc:
                        st.session_state["hybrid_live_prediction"] = None
                        st.error(f"Gagal menyiapkan fitur teknikal live: {exc}")
                    else:
                        if hybrid_live_technical_df.empty:
                            st.session_state["hybrid_live_prediction"] = None
                            st.error("Data teknikal tidak cukup untuk menjalankan prediksi hybrid live.")
                        else:
                            live_news_df = pd.DataFrame()
                            live_news_count = 0
                            live_sentiment_sum = 0.0
                            live_sentiment_mean = 0.0
                            live_bullish_ratio = 0.0
                            live_bearish_ratio = 0.0
                            live_neutral_ratio = 1.0

                            try:
                                live_news_df = get_stock_news("RTX", limit=100)
                            except Exception as exc:
                                st.warning(f"Gagal mengambil berita live, sentimen di-set netral: {exc}")
                                live_news_df = pd.DataFrame()

                            if live_news_df is not None and not live_news_df.empty:
                                live_news_df = live_news_df.copy()
                                live_news_df['title'] = live_news_df['title'].fillna('').astype(str)
                                live_news_df['sentiment_data'] = live_news_df['title'].apply(analyze_sentiment)
                                live_news_df['compound'] = live_news_df['sentiment_data'].apply(lambda x: x['score'])
                                live_news_df['sentiment'] = live_news_df['sentiment_data'].apply(lambda x: x['sentiment'])

                                live_news_count = len(live_news_df)
                                live_sentiment_sum = float(live_news_df['compound'].sum())
                                live_sentiment_mean = float(live_news_df['compound'].mean())
                                live_bullish_ratio = float((live_news_df['sentiment'] == 'Positif').mean())
                                live_bearish_ratio = float((live_news_df['sentiment'] == 'Negatif').mean())
                                live_neutral_ratio = float((live_news_df['sentiment'] == 'Netral').mean())

                            latest_row = hybrid_live_technical_df.iloc[-1:].copy()
                            latest_row['Price'] = latest_row['Close']
                            latest_row['News_Count'] = live_news_count
                            latest_row['News_Positive'] = int(round(live_bullish_ratio * live_news_count))
                            latest_row['News_Negative'] = int(round(live_bearish_ratio * live_news_count))
                            latest_row['News_Neutral'] = int(round(live_neutral_ratio * live_news_count))
                            latest_row['News_Sentiment_Sum'] = live_sentiment_sum
                            latest_row['News_Sentiment_Avg'] = live_sentiment_mean
                            latest_row['News_Bullish_Ratio'] = live_bullish_ratio if live_news_count > 0 else 0.0
                            latest_row['News_Bearish_Ratio'] = live_bearish_ratio if live_news_count > 0 else 0.0
                            latest_row['News_Has_News'] = 1 if live_news_count > 0 else 0

                            mandatory_cols = ['Price', 'Close', 'High', 'Low', 'Open', 'Volume']
                            ordered_cols = mandatory_cols + [col for col in hybrid_feature_cols if col not in mandatory_cols]
                            latest_row = latest_row.reindex(columns=ordered_cols, fill_value=0)

                            model_input_row = latest_row.reindex(columns=hybrid_feature_cols, fill_value=0)
                            X_live_scaled = hybrid_results['scaler'].transform(model_input_row)
                            live_model_pred_pct = float(hybrid_results['model'].predict(X_live_scaled)[0])

                            technical_base_df = hybrid_live_technical_df.copy()
                            hist_returns = technical_base_df['Close'].pct_change().dropna()
                            daily_volatility = float(hist_returns.std()) if len(hist_returns) > 1 else 0.0
                            daily_mean_return = float(hist_returns.mean()) if len(hist_returns) > 0 else 0.0

                            recent_5d = float(technical_base_df['Close'].tail(5).pct_change().mean()) if len(technical_base_df) >= 5 else daily_mean_return
                            recent_10d = float(technical_base_df['Close'].tail(10).pct_change().mean()) if len(technical_base_df) >= 10 else daily_mean_return
                            recent_20d = float(technical_base_df['Close'].tail(20).pct_change().mean()) if len(technical_base_df) >= 20 else daily_mean_return
                            recent_trend = (recent_5d * 0.5 + recent_10d * 0.3 + recent_20d * 0.2)

                            training_days = max(len(hist_returns), 1)
                            total_return = (technical_base_df['Close'].iloc[-1] / technical_base_df['Close'].iloc[0]) - 1
                            annualized_return = ((1 + total_return) ** (252 / training_days)) - 1 if total_return > -1 else -0.10

                            max_annualized_return = 0.15
                            min_annualized_return = -0.10
                            annualized_return_capped = np.clip(annualized_return, min_annualized_return, max_annualized_return)
                            expected_daily_return = annualized_return_capped / 252
                            expected_daily_return = max(expected_daily_return, 0.0001)

                            forecast_horizon = 7
                            if forecast_horizon <= 5:
                                mu = live_model_pred_pct * 0.6 + recent_trend * 0.3 + expected_daily_return * 0.1
                            elif forecast_horizon <= 22:
                                mu = live_model_pred_pct * 0.3 + recent_trend * 0.2 + expected_daily_return * 0.5
                            else:
                                mu = expected_daily_return * 0.8 + recent_20d * 0.2
                                mu = max(mu, expected_daily_return * 0.3)

                            sigma = daily_volatility * 0.5
                            daily_shocks = np.random.normal(0, 1, forecast_horizon)
                            cumulative_log_return = 0.0
                            tracking_date = technical_base_df.index[-1]
                            initial_price = float(technical_base_df['Close'].iloc[-1])
                            forecast_rows = []

                            for i in range(1, forecast_horizon + 1):
                                daily_log_return = (mu - 0.5 * sigma**2) + sigma * daily_shocks[i - 1]
                                cumulative_log_return += daily_log_return

                                pred_price = initial_price * np.exp(cumulative_log_return)
                                max_move = 2.5 * sigma * np.sqrt(i)
                                absolute_min = max(initial_price * np.exp(-max_move), initial_price * 0.50)
                                absolute_max = min(initial_price * np.exp(max_move), initial_price * 2.00)
                                pred_price = max(absolute_min, min(absolute_max, pred_price))

                                tracking_date = tracking_date + timedelta(days=1)
                                while tracking_date.weekday() >= 5:
                                    tracking_date += timedelta(days=1)

                                forecast_rows.append({
                                    'date': tracking_date,
                                    'predicted_price': float(pred_price),
                                    'predicted_change_pct': ((float(pred_price) - initial_price) / initial_price) * 100,
                                    'confidence': max(50, 98 - 48 * np.sqrt(i / forecast_horizon))
                                })

                            hybrid_live_forecast_df = pd.DataFrame(forecast_rows)
                            st.session_state["hybrid_live_prediction"] = {
                                'forecast_df': hybrid_live_forecast_df,
                                'initial_price': initial_price,
                                'live_model_pred_pct': live_model_pred_pct,
                                'live_news_count': live_news_count,
                                'live_sentiment_mean': live_sentiment_mean,
                                'live_bullish_ratio': live_bullish_ratio,
                                'live_bearish_ratio': live_bearish_ratio,
                                'live_neutral_ratio': live_neutral_ratio,
                                'latest_date': technical_base_df.index[-1],
                                'technical_base_df': technical_base_df,
                            }

            hybrid_live_prediction = st.session_state.get("hybrid_live_prediction")
            if hybrid_live_prediction:
                forecast_df = hybrid_live_prediction['forecast_df']
                technical_base_df = hybrid_live_prediction['technical_base_df']

                col_live_1, col_live_2, col_live_3, col_live_4 = st.columns(4)
                with col_live_1:
                    st.metric("Harga Dasar", f"${hybrid_live_prediction['initial_price']:.2f}")
                with col_live_2:
                    st.metric("Berita Live", f"{hybrid_live_prediction['live_news_count']}")
                with col_live_3:
                    st.metric("Sentimen Rata-rata", f"{hybrid_live_prediction['live_sentiment_mean']:+.4f}")
                with col_live_4:
                    st.metric("Prediksi Model", f"{hybrid_live_prediction['live_model_pred_pct']*100:+.2f}%")

                st.caption(
                    f"Bullish {hybrid_live_prediction['live_bullish_ratio']:.2%} | Bearish {hybrid_live_prediction['live_bearish_ratio']:.2%} | Netral {hybrid_live_prediction['live_neutral_ratio']:.2%}"
                )

                st.markdown("#### Grafik Prediksi Hybrid")
                recent_history = technical_base_df.tail(30)
                fig_hybrid_live = go.Figure()
                fig_hybrid_live.add_trace(go.Scatter(
                    x=recent_history.index,
                    y=recent_history['Close'],
                    mode='lines',
                    name='Historis',
                    line=dict(color='#3b82f6', width=2.5)
                ))
                fig_hybrid_live.add_trace(go.Scatter(
                    x=forecast_df['date'],
                    y=forecast_df['predicted_price'],
                    mode='lines+markers',
                    name='Hybrid Live Forecast',
                    line=dict(color='#f59e0b', width=3, dash='dash'),
                    marker=dict(size=8, color='#f59e0b')
                ))
                fig_hybrid_live.update_layout(
                    height=420,
                    hovermode='x unified',
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='white'),
                    xaxis=dict(title='Tanggal', gridcolor='rgba(255,255,255,0.1)'),
                    yaxis=dict(title='Harga ($)', gridcolor='rgba(255,255,255,0.1)'),
                    legend=dict(bgcolor='rgba(30,30,30,0.8)')
                )
                st.plotly_chart(fig_hybrid_live, width='stretch')

                st.markdown("#### Ringkasan Harga Prediksi")
                summary_df = forecast_df.copy()
                summary_df['date'] = pd.to_datetime(summary_df['date']).dt.strftime('%Y-%m-%d')
                summary_df['predicted_price'] = summary_df['predicted_price'].map(lambda x: f"${x:,.2f}")
                summary_df['predicted_change_pct'] = summary_df['predicted_change_pct'].map(lambda x: f"{x:+.2f}%")
                summary_df['confidence'] = summary_df['confidence'].map(lambda x: f"{x:.1f}%")
                st.markdown(
                    """
                    <style>
                    .hybrid-live-preview-wrap {
                        background: #ffffff;
                        border: 1px solid rgba(15, 23, 42, 0.15);
                        border-radius: 14px;
                        overflow: hidden;
                        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.18);
                        margin-top: 0.75rem;
                    }
                    .hybrid-live-preview-table {
                        width: 100%;
                        border-collapse: collapse;
                        color: #0f172a;
                        font-size: 0.92rem;
                    }
                    .hybrid-live-preview-table thead th {
                        position: sticky;
                        top: 0;
                        background: #1e293b;
                        color: #ffffff;
                        text-align: left;
                        padding: 0.8rem 0.75rem;
                        border-bottom: 1px solid #334155;
                        white-space: nowrap;
                    }
                    .hybrid-live-preview-table tbody td {
                        padding: 0.7rem 0.75rem;
                        border-bottom: 1px solid #e2e8f0;
                        color: #0f172a !important;
                        background: #ffffff;
                        white-space: nowrap;
                    }
                    .hybrid-live-preview-table tbody tr:nth-child(even) td {
                        background: #f8fafc;
                    }
                    .hybrid-live-preview-table tbody tr:hover td {
                        background: #e0f2fe;
                    }
                    </style>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown(
                    f"<div class='hybrid-live-preview-wrap'>{summary_df.to_html(index=False, escape=False, classes='hybrid-live-preview-table')}</div>",
                    unsafe_allow_html=True,
                )
            elif st.session_state.get("hybrid_live_prediction") is None:
                st.info("Klik tombol di atas untuk menjalankan prediksi hybrid live 7 hari ke depan.")
    
    # TAB 8: SMA Parameter Tuning
    with tab9:
        st.markdown("<h2 class='neon-text' style='text-align: center; margin-bottom: 2rem;'>OPTIMASI PARAMETER SMA</h2>", unsafe_allow_html=True)
        
        st.info("""
        ** Tentang Tab Ini:**
        
        Tab ini memungkinkan Anda untuk bereksperimen dengan berbagai kombinasi parameter SMA (Simple Moving Average) 
        dan melihat bagaimana performa model berubah. Program utama tetap menggunakan parameter default [5, 10, 20].
        
        **Cara Kerja:**
        1. Pilih 3 periode SMA yang ingin Anda uji
        2. Klik "Jalankan Optimasi" untuk melatih model dengan parameter baru
        3. Bandingkan hasilnya dengan model default
        4. Lihat rekomendasi parameter terbaik berdasarkan MAPE terendah
        """)
        
        st.markdown("---")
        
        # Input untuk custom SMA periods
        st.markdown("###  Pengaturan Parameter SMA")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            sma1 = st.number_input("SMA Period 1 (Pendek)", min_value=3, max_value=50, value=5, step=1)
        with col2:
            sma2 = st.number_input("SMA Period 2 (Menengah)", min_value=5, max_value=100, value=10, step=1)
        with col3:
            sma3 = st.number_input("SMA Period 3 (Panjang)", min_value=10, max_value=200, value=20, step=1)
        
        custom_sma_periods = sorted([sma1, sma2, sma3])
        
        # Validasi input
        if len(set(custom_sma_periods)) != 3:
            st.error("[!] Ketiga periode SMA harus berbeda!")
        elif custom_sma_periods[0] >= custom_sma_periods[1] or custom_sma_periods[1] >= custom_sma_periods[2]:
            st.warning(f"[!] Period akan otomatis diurutkan: {custom_sma_periods}")
        
        st.info(f"**Parameter yang akan diuji:** SMA {custom_sma_periods[0]}, SMA {custom_sma_periods[1]}, SMA {custom_sma_periods[2]}")
        
        st.markdown("---")
        
        # Tombol untuk menjalankan optimasi
        if st.button("Jalankan Optimasi", type="primary", width='stretch'):
            with st.spinner(f"Melatih model dengan parameter SMA {custom_sma_periods}..."):
                try:
                    # Prepare data dengan custom SMA
                    df_custom = df.copy()
                    df_custom = engineer_features(df_custom, sma_periods=custom_sma_periods)
                    df_custom = df_custom.dropna()
                    
                    # Target
                    df_custom['Target'] = df_custom['Close'].pct_change(1).shift(-1)
                    df_custom = df_custom.dropna()
                    
                    # Features
                    X_custom = df_custom.drop(['Target', 'Date'], axis=1, errors='ignore')
                    y_custom = df_custom['Target']
                    
                    # Split data sesuai pipeline skripsi dan model utama (85:15)
                    split_idx = int(len(X_custom) * 0.85)
                    X_train_custom = X_custom.iloc[:split_idx]
                    X_test_custom = X_custom.iloc[split_idx:]
                    y_train_custom = y_custom.iloc[:split_idx]
                    y_test_custom = y_custom.iloc[split_idx:]
                    
                    # Train model
                    model_custom = XGBRegressor(
                        n_estimators=200,
                        learning_rate=0.05,
                        max_depth=5,
                        random_state=42,
                        verbosity=0
                    )
                    model_custom.fit(X_train_custom, y_train_custom)
                    
                    # Predictions
                    y_pred_custom = model_custom.predict(X_test_custom)
                    
                    # Metrics
                    mape_custom = np.mean(np.abs((y_test_custom - y_pred_custom) / (y_test_custom + 1e-10))) * 100
                    r2_custom = r2_score(y_test_custom, y_pred_custom)
                    mae_custom = mean_absolute_error(y_test_custom, y_pred_custom)
                    rmse_custom = np.sqrt(mean_squared_error(y_test_custom, y_pred_custom))
                    
                    # Konversi ke harga - pastikan panjang array sama
                    prices_test = df_custom['Close'].iloc[split_idx:split_idx+len(y_test_custom)].values
                    actual_prices = prices_test * (1 + y_test_custom.values)
                    predicted_prices = prices_test * (1 + y_pred_custom)
                    mae_price_custom = mean_absolute_error(actual_prices, predicted_prices)
                    rmse_price_custom = np.sqrt(mean_squared_error(actual_prices, predicted_prices))
                    
                    # Simpan hasil ke session state
                    st.session_state['custom_results'] = {
                        'sma_periods': custom_sma_periods,
                        'mape': mape_custom,
                        'r2': r2_custom,
                        'mae': mae_custom,
                        'rmse': rmse_custom,
                        'mae_price': mae_price_custom,
                        'rmse_price': rmse_price_custom,
                        'model': model_custom,
                        'feature_importance': dict(zip(X_custom.columns, model_custom.feature_importances_))
                    }
                    
                    st.success(f"Optimasi selesai! Model dengan SMA {custom_sma_periods} telah dilatih.")
                    
                except Exception as e:
                    st.error(f"Terjadi kesalahan: {str(e)}")
        
        # Tampilkan hasil perbandingan jika ada
        if 'custom_results' in st.session_state:
            st.markdown("---")
            st.markdown("###  Hasil Perbandingan")
            
            custom_res = st.session_state['custom_results']
            default_periods = [5, 10, 20]
            
            # Model default (dari results yang sudah ada)
            default_mape = results['metrics']['MAPE']
            default_r2 = results['metrics']['R2']
            default_mae_price = results['metrics']['MAE']
            default_rmse_price = results['metrics']['RMSE']
            
            # Tabel perbandingan
            comparison_df = pd.DataFrame({
                'Metrik': ['MAPE (%)', 'R2 Score', 'MAE Harga ($)', 'RMSE Harga ($)'],
                f'Default [{default_periods[0]},{default_periods[1]},{default_periods[2]}]': [
                    f"{default_mape:.4f}%",
                    f"{default_r2:.6f}",
                    f"${default_mae_price:.2f}",
                    f"${default_rmse_price:.2f}"
                ],
                f'Custom [{custom_res["sma_periods"][0]},{custom_res["sma_periods"][1]},{custom_res["sma_periods"][2]}]': [
                    f"{custom_res['mape']:.4f}%",
                    f"{custom_res['r2']:.6f}",
                    f"${custom_res['mae_price']:.2f}",
                    f"${custom_res['rmse_price']:.2f}"
                ],
                'Selisih': [
                    f"{custom_res['mape'] - default_mape:.4f}%",
                    f"{custom_res['r2'] - default_r2:.6f}",
                    f"${custom_res['mae_price'] - default_mae_price:.2f}",
                    f"${custom_res['rmse_price'] - default_rmse_price:.2f}"
                ]
            })
            
            # Gunakan st.table untuk dark theme compatibility
            st.table(comparison_df)
            
            # Interpretasi hasil
            st.markdown("###  Interpretasi Hasil")
            
            if custom_res['mape'] < default_mape:
                improvement = default_mape - custom_res['mape']
                improvement_pct = (improvement / default_mape) * 100
                st.success(f"""
                **Model Custom LEBIH BAIK!**
                
                - MAPE berkurang sebesar **{improvement:.4f}%** ({improvement_pct:.2f}% improvement)
                - Parameter SMA **{custom_res['sma_periods']}** memberikan prediksi yang lebih akurat
                - Pertimbangkan untuk menggunakan parameter ini dalam model final
                """)
            elif custom_res['mape'] == default_mape:
                st.info(f"""
                 **Model Custom SETARA dengan Default**
                
                - Tidak ada perbedaan signifikan dalam performa
                - Parameter SMA **{custom_res['sma_periods']}** menghasilkan hasil yang sama
                - Gunakan parameter default untuk konsistensi
                """)
            else:
                degradation = custom_res['mape'] - default_mape
                degradation_pct = (degradation / default_mape) * 100
                st.warning(f"""
                [!] **Model Default LEBIH BAIK**
                
                - MAPE meningkat sebesar **{degradation:.4f}%** ({degradation_pct:.2f}% degradation)
                - Parameter SMA **{default_periods}** tetap menjadi pilihan terbaik
                - Parameter custom **{custom_res['sma_periods']}** kurang optimal untuk data ini
                """)
            
            # Top 10 Feature Importance
            st.markdown("###  Top 10 Fitur Terpenting (Model Custom)")
            
            feature_imp = custom_res['feature_importance']
            top_features = sorted(feature_imp.items(), key=lambda x: x[1], reverse=True)[:10]
            
            # Buat DataFrame dengan format yang lebih baik
            imp_df = pd.DataFrame({
                'Peringkat': range(1, len(top_features) + 1),
                'Fitur': [f[0] for f in top_features],
                'Importance Score': [f[1] for f in top_features]
            })
            
            # Format untuk tampilan
            imp_df_display = imp_df.copy()
            imp_df_display['Importance Score'] = imp_df_display['Importance Score'].apply(lambda x: f"{x:.6f}")
            
            st.dataframe(
                imp_df_display,
                width='stretch',
                hide_index=True,
                column_config={
                    "Peringkat": st.column_config.NumberColumn("Rank", width="small"),
                    "Fitur": st.column_config.TextColumn("Nama Fitur", width="medium"),
                    "Importance Score": st.column_config.TextColumn("Score", width="medium")
                }
            )
            
            # Visualisasi feature importance
            fig_imp = go.Figure()
            fig_imp.add_trace(go.Bar(
                x=[f[1] for f in top_features],
                y=[f[0] for f in top_features],
                orientation='h',
                marker=dict(
                    color=[f[1] for f in top_features],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Importance")
                )
            ))
            
            fig_imp.update_layout(
                title="Feature Importance - Model Custom",
                xaxis_title="Importance Score",
                yaxis_title="Fitur",
                template="plotly_dark",
                height=500,
                yaxis=dict(autorange="reversed")
            )
            
            st.plotly_chart(fig_imp, width='stretch')
            
            # Rekomendasi
       #     st.markdown("###  Rekomendasi untuk Skripsi")
            
           
            
        else:
            st.info(" Klik tombol **'Jalankan Optimasi'** di atas untuk mulai bereksperimen dengan parameter SMA")
        
        # Preset configurations untuk dicoba
        st.markdown("---")
        st.markdown("###  Konfigurasi Preset (Saran untuk Dicoba)")
        
        preset_col1, preset_col2, preset_col3 = st.columns(3)
        
        with preset_col1:
            st.markdown("""
            **Konfigurasi Agresif**
            - SMA 3, 7, 15
            - Cocok untuk trading jangka pendek
            - Responsif terhadap perubahan harga
            """)
        
        with preset_col2:
            st.markdown("""
            **Konfigurasi Moderat**
            - SMA 10, 20, 50
            - Cocok untuk swing trading
            - Keseimbangan responsif & stabil
            """)
        
        with preset_col3:
            st.markdown("""
            **Konfigurasi Konservatif**
            - SMA 20, 50, 100
            - Cocok untuk investasi jangka panjang
            - Lebih stabil, kurang noise
            """)
            


if __name__ == "__main__":
    main()
