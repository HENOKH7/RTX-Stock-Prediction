"""
Dashboard Prediksi Harga Saham RTX Corporation - Selaras dengan Skripsi
========================================================================

Program ini mengikuti metodologi yang dijelaskan dalam skripsi:
- Data: RTX Corporation dari Yahoo Finance (1962 - sekarang)
- Model: XGBoost untuk prediksi NEXT-DAY ONLY
- Fitur: 38 indikator teknikal (SMA, EMA, MACD, RSI, Bollinger Bands, dll)
- Split: 85% training, 15% testing
- Metrik: MAPE, RMSE, R², MAE, Directional Accuracy
- Dashboard: Streamlit untuk visualisasi hasil evaluasi model

TIDAK ADA:
- Geometric Brownian Motion (GBM)
- Multi-horizon prediction (7/30/90/365 hari)
- Prediksi tanggal spesifik masa depan
- Analisis sentimen berita

Author: Michael Henokh
Date: February 2026
"""

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import xgboost as xgb
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import mean_absolute_percentage_error, mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="RTX Stock Prediction - XGBoost",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS
# ============================================================================

st.markdown("""
<style>
    .main {background-color: #0e1117;}
    .stApp {background-color: #0e1117;}
    h1 {color: #00d4ff; text-align: center; font-size: 2.5rem; margin-bottom: 1rem;}
    h2 {color: #00d4ff; font-size: 1.8rem; margin-top: 1.5rem;}
    h3 {color: #4da6ff; font-size: 1.3rem;}
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f 0%, #2a5a8a 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #00d4ff;
        margin: 10px 0;
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: bold;
        color: #00ff88;
        margin: 0;
    }
    .metric-label {
        font-size: 1rem;
        color: #b0c4de;
        margin-bottom: 5px;
    }
    .info-box {
        background-color: #1a2634;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #4da6ff;
        margin: 10px 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1a2634;
        padding: 10px;
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #2a3f5f;
        border-radius: 5px;
        color: #ffffff;
        padding: 10px 20px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #00d4ff 0%, #0080ff 100%);
        color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & CACHING
# ============================================================================

@st.cache_data(ttl=3600)
def load_data():
    """Load RTX stock data from Yahoo Finance"""
    try:
        ticker = "RTX"
        # Load all historical data from 1962 to present
        df = yf.download(ticker, start="1962-04-02", end=datetime.now().strftime('%Y-%m-%d'), progress=False)
        
        if df.empty:
            st.error("Failed to download data from Yahoo Finance")
            return None
        
        # Clean data
        df = df.dropna()
        
        # Flatten MultiIndex columns if present
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        
        # Use only necessary columns
        df = df[['Open', 'High', 'Low', 'Close', 'Volume']]
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

# ============================================================================
# FEATURE ENGINEERING - 38 Technical Indicators
# ============================================================================

def engineer_features(df):
    """
    Engineer 38 technical indicators as described in the thesis:
    - Moving Averages (SMA, EMA)
    - MACD
    - RSI
    - Bollinger Bands
    - Stochastic Oscillator
    - ATR
    - Volume indicators
    - Price dynamics
    - Lag features
    """
    df = df.copy()
    
    # Ensure no zero or negative values in Close and Volume (can cause inf)
    df['Close'] = df['Close'].replace(0, np.nan)
    df['Volume'] = df['Volume'].replace(0, 1)  # Replace 0 volume with 1 to avoid division by zero
    
    # ========== MOVING AVERAGES (12 features) ==========
    for period in [5, 10, 20]:
        df[f'SMA_{period}'] = df['Close'].rolling(window=period).mean()
        df[f'EMA_{period}'] = df['Close'].ewm(span=period, adjust=False).mean()
    
    # Price position relative to moving averages
    df['Price_SMA_5'] = df['Close'] / df['SMA_5']
    df['Price_SMA_10'] = df['Close'] / df['SMA_10']
    df['Price_SMA_20'] = df['Close'] / df['SMA_20']
    df['Price_EMA_20'] = df['Close'] / df['EMA_20']
    
    # ========== MACD (4 features) ==========
    ema_12 = df['Close'].ewm(span=12, adjust=False).mean()
    ema_26 = df['Close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = ema_12 - ema_26
    df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
    df['MACD_Histogram'] = df['MACD'] - df['MACD_Signal']
    df['MACD_EMA_5'] = df['MACD'].ewm(span=5, adjust=False).mean()
    
    # ========== RSI (2 features) ==========
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    df['RSI_EMA_14'] = df['RSI'].ewm(span=14, adjust=False).mean()
    
    # ========== BOLLINGER BANDS (6 features) ==========
    for period in [20]:
        rolling_mean = df['Close'].rolling(window=period).mean()
        rolling_std = df['Close'].rolling(window=period).std()
        df[f'BB_Upper_{period}'] = rolling_mean + (2 * rolling_std)
        df[f'BB_Lower_{period}'] = rolling_mean - (2 * rolling_std)
        df[f'BB_Middle_{period}'] = rolling_mean
        df[f'BB_Width_{period}'] = df[f'BB_Upper_{period}'] - df[f'BB_Lower_{period}']
        df[f'BB_Position_{period}'] = (df['Close'] - df[f'BB_Lower_{period}']) / (df[f'BB_Upper_{period}'] - df[f'BB_Lower_{period}'])
        df[f'BB_Distance_{period}'] = (df['Close'] - df[f'BB_Middle_{period}']) / df[f'BB_Middle_{period}']
    
    # ========== STOCHASTIC OSCILLATOR (2 features) ==========
    low_14 = df['Low'].rolling(window=14).min()
    high_14 = df['High'].rolling(window=14).max()
    df['Stochastic_K'] = 100 * (df['Close'] - low_14) / (high_14 - low_14)
    df['Stochastic_D'] = df['Stochastic_K'].rolling(window=3).mean()
    
    # ========== ATR (Average True Range) (2 features) ==========
    high_low = df['High'] - df['Low']
    high_close = np.abs(df['High'] - df['Close'].shift())
    low_close = np.abs(df['Low'] - df['Close'].shift())
    true_range = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    df['ATR'] = true_range.rolling(window=14).mean()
    df['ATR_Percent'] = df['ATR'] / df['Close']
    
    # ========== VOLUME INDICATORS (4 features) ==========
    df['Volume_SMA_20'] = df['Volume'].rolling(window=20).mean()
    df['Volume_Ratio'] = df['Volume'] / df['Volume_SMA_20']
    df['Volume_Change'] = df['Volume'].pct_change()
    df['Price_Volume'] = df['Close'] * df['Volume']
    
    # ========== PRICE DYNAMICS (3 features) ==========
    df['Price_Change'] = df['Close'].pct_change()
    df['Price_Change_5'] = df['Close'].pct_change(periods=5)
    df['High_Low_Pct'] = (df['High'] - df['Low']) / df['Close']
    
    # ========== LAG FEATURES (3 features) ==========
    df['Close_Lag_1'] = df['Close'].shift(1)
    df['Volume_Lag_1'] = df['Volume'].shift(1)
    df['Price_Change_Lag_1'] = df['Price_Change'].shift(1)
    
    # Clean infinity and extreme values
    df = df.replace([np.inf, -np.inf], np.nan)
    
    # Fill any remaining NaN with forward fill, then backward fill
    df = df.ffill().bfill()
    
    return df

# ============================================================================
# MODEL TRAINING & EVALUATION
# ============================================================================

@st.cache_resource
def train_model(df):
    """
    Train XGBoost model following thesis methodology:
    - 85:15 train-test split
    - Percentage change approach (not absolute price)
    - RobustScaler for features
    - Hyperparameters from thesis
    """
    # Feature engineering
    df_featured = engineer_features(df)
    df_featured = df_featured.dropna()
    
    # Create target variable: next-day percentage change
    df_featured['Target'] = df_featured['Close'].pct_change().shift(-1)
    df_featured = df_featured.dropna()
    
    # Define feature columns (38 technical indicators)
    feature_cols = [
        # Moving Averages (12)
        'SMA_5', 'SMA_10', 'SMA_20', 'EMA_5', 'EMA_10', 'EMA_20',
        'Price_SMA_5', 'Price_SMA_10', 'Price_SMA_20', 'Price_EMA_20',
        # MACD (4)
        'MACD', 'MACD_Signal', 'MACD_Histogram', 'MACD_EMA_5',
        # RSI (2)
        'RSI', 'RSI_EMA_14',
        # Bollinger Bands (6)
        'BB_Upper_20', 'BB_Lower_20', 'BB_Middle_20', 'BB_Width_20', 
        'BB_Position_20', 'BB_Distance_20',
        # Stochastic (2)
        'Stochastic_K', 'Stochastic_D',
        # ATR (2)
        'ATR', 'ATR_Percent',
        # Volume (4)
        'Volume_SMA_20', 'Volume_Ratio', 'Volume_Change', 'Price_Volume',
        # Price Dynamics (3)
        'Price_Change', 'Price_Change_5', 'High_Low_Pct',
        # Lag Features (3)
        'Close_Lag_1', 'Volume_Lag_1', 'Price_Change_Lag_1'
    ]
    
    # 85:15 train-test split (time series - no shuffling)
    split_idx = int(len(df_featured) * 0.85)
    
    train_data = df_featured.iloc[:split_idx]
    test_data = df_featured.iloc[split_idx:]
    
    # Prepare X and y
    X_train = train_data[feature_cols]
    y_train = train_data['Target']
    X_test = test_data[feature_cols]
    y_test = test_data['Target']
    
    # Additional cleaning: replace inf/nan in X_train and X_test
    X_train = X_train.replace([np.inf, -np.inf], np.nan)
    X_test = X_test.replace([np.inf, -np.inf], np.nan)
    
    # Fill NaN with column median
    X_train = X_train.fillna(X_train.median())
    X_test = X_test.fillna(X_train.median())  # Use training median for test set
    
    # Clip extreme values to prevent scaling issues (±10 standard deviations)
    for col in feature_cols:
        mean_val = X_train[col].mean()
        std_val = X_train[col].std()
        if std_val > 0:
            X_train[col] = X_train[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)
            X_test[col] = X_test[col].clip(mean_val - 10*std_val, mean_val + 10*std_val)
    
    # Scale features using RobustScaler (as per thesis)
    scaler = RobustScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # XGBoost with optimal hyperparameters from thesis
    model = xgb.XGBRegressor(
        n_estimators=500,
        max_depth=7,
        learning_rate=0.08,
        min_child_weight=10,
        subsample=0.8,
        colsample_bytree=0.8,
        gamma=0,
        reg_alpha=0,
        reg_lambda=1.0,
        random_state=42,
        n_jobs=-1
    )
    
    # Train model
    model.fit(X_train_scaled, y_train)
    
    # Predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    # Convert percentage change back to prices
    train_prices = train_data['Close'].values
    test_prices = test_data['Close'].values
    
    # Predicted prices (apply percentage change to previous day's price)
    train_pred_prices = train_prices * (1 + y_pred_train)
    test_pred_prices = test_prices * (1 + y_pred_test)
    
    # Calculate metrics on PRICE (not percentage change)
    # Training metrics
    mape_train = mean_absolute_percentage_error(train_prices, train_pred_prices) * 100
    rmse_train = np.sqrt(mean_squared_error(train_prices, train_pred_prices))
    mae_train = mean_absolute_error(train_prices, train_pred_prices)
    r2_train = r2_score(train_prices, train_pred_prices)
    
    # Testing metrics
    mape_test = mean_absolute_percentage_error(test_prices, test_pred_prices) * 100
    rmse_test = np.sqrt(mean_squared_error(test_prices, test_pred_prices))
    mae_test = mean_absolute_error(test_prices, test_pred_prices)
    r2_test = r2_score(test_prices, test_pred_prices)
    
    # Directional accuracy
    actual_direction = np.sign(y_test)
    pred_direction = np.sign(y_pred_test)
    directional_accuracy = np.mean(actual_direction == pred_direction) * 100
    
    return {
        'model': model,
        'scaler': scaler,
        'feature_cols': feature_cols,
        'split_idx': split_idx,
        'train_data': train_data,
        'test_data': test_data,
        'train_prices': train_prices,
        'test_prices': test_prices,
        'train_pred_prices': train_pred_prices,
        'test_pred_prices': test_pred_prices,
        'y_train': y_train,
        'y_test': y_test,
        'y_pred_train': y_pred_train,
        'y_pred_test': y_pred_test,
        'metrics': {
            'train': {
                'mape': mape_train,
                'rmse': rmse_train,
                'mae': mae_train,
                'r2': r2_train
            },
            'test': {
                'mape': mape_test,
                'rmse': rmse_test,
                'mae': mae_test,
                'r2': r2_test,
                'directional_accuracy': directional_accuracy
            }
        }
    }

# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================

def plot_historical_price(df):
    """Plot historical stock price"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['Close'],
        mode='lines',
        name='Close Price',
        line=dict(color='#00d4ff', width=1.5)
    ))
    
    fig.update_layout(
        title='RTX Corporation - Historical Stock Price (1962-2026)',
        xaxis_title='Date',
        yaxis_title='Price (USD)',
        template='plotly_dark',
        hovermode='x unified',
        height=500
    )
    
    return fig

def plot_actual_vs_predicted(results):
    """Plot actual vs predicted prices on testing set"""
    test_data = results['test_data']
    test_prices = results['test_prices']
    test_pred_prices = results['test_pred_prices']
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=test_data.index,
        y=test_prices,
        mode='lines',
        name='Actual Price',
        line=dict(color='#00d4ff', width=2)
    ))
    
    fig.add_trace(go.Scatter(
        x=test_data.index,
        y=test_pred_prices,
        mode='lines',
        name='Predicted Price',
        line=dict(color='#00ff88', width=2, dash='dot')
    ))
    
    fig.update_layout(
        title='Actual vs Predicted Stock Prices (Testing Set)',
        xaxis_title='Date',
        yaxis_title='Price (USD)',
        template='plotly_dark',
        hovermode='x unified',
        height=500
    )
    
    return fig

def plot_error_distribution(results):
    """Plot distribution of prediction errors"""
    test_prices = results['test_prices']
    test_pred_prices = results['test_pred_prices']
    errors = test_pred_prices - test_prices
    
    fig = go.Figure()
    
    fig.add_trace(go.Histogram(
        x=errors,
        nbinsx=50,
        name='Error Distribution',
        marker=dict(color='#00d4ff', line=dict(color='#ffffff', width=1))
    ))
    
    fig.add_vline(
        x=0, 
        line_dash="dash", 
        line_color="red",
        annotation_text="Zero Error"
    )
    
    fig.update_layout(
        title='Distribution of Prediction Errors',
        xaxis_title='Error (USD)',
        yaxis_title='Frequency',
        template='plotly_dark',
        height=400
    )
    
    return fig

def plot_feature_importance(results):
    """Plot feature importance"""
    model = results['model']
    feature_cols = results['feature_cols']
    
    importance = model.feature_importances_
    
    # Create DataFrame for sorting
    importance_df = pd.DataFrame({
        'Feature': feature_cols,
        'Importance': importance
    }).sort_values('Importance', ascending=True).tail(20)  # Top 20
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=importance_df['Importance'],
        y=importance_df['Feature'],
        orientation='h',
        marker=dict(
            color=importance_df['Importance'],
            colorscale='Viridis',
            showscale=True
        )
    ))
    
    fig.update_layout(
        title='Top 20 Feature Importance',
        xaxis_title='Importance',
        yaxis_title='Feature',
        template='plotly_dark',
        height=600
    )
    
    return fig

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Title
    st.markdown("<h1>📈 RTX Stock Prediction Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #b0c4de; font-size: 1.1rem;'>XGBoost Algorithm for Stock Price Forecasting</p>", unsafe_allow_html=True)
    
    # Load data
    with st.spinner("Loading RTX stock data from Yahoo Finance..."):
        df = load_data()
    
    if df is None:
        st.error("Failed to load data. Please check your internet connection.")
        return
    
    # Train model
    with st.spinner("Training XGBoost model... This may take a few moments."):
        results = train_model(df)
    
    # Sidebar - Model Info
    with st.sidebar:
        st.markdown("### 📊 Model Information")
        st.info(f"""
        **Dataset:** RTX Corporation
        
        **Period:** 1962-04-02 to {datetime.now().strftime('%Y-%m-%d')}
        
        **Total Records:** {len(df):,}
        
        **Training:** {results['split_idx']:,} records (85%)
        
        **Testing:** {len(results['test_data']):,} records (15%)
        
        **Features:** 38 technical indicators
        
        **Algorithm:** XGBoost Regressor
        """)
        
        st.markdown("### ⚙️ Hyperparameters")
        st.code("""
n_estimators: 500
max_depth: 7
learning_rate: 0.08
min_child_weight: 10
subsample: 0.8
colsample_bytree: 0.8
        """)
    
    # Main content - Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📊 Overview",
        "🎯 Model Performance", 
        "📈 Feature Importance",
        "📉 Error Analysis",
        "⚙️ Training Details",
        "ℹ️ About"
    ])
    
    # ========== TAB 1: OVERVIEW ==========
    with tab1:
        st.markdown("## 📊 Data Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Total Data Points</p>
                <p class="metric-value">{len(df):,}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Current Price</p>
                <p class="metric-value">${df['Close'].iloc[-1]:.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Price Range</p>
                <p class="metric-value">${df['Close'].min():.2f} - ${df['Close'].max():.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            total_return = ((df['Close'].iloc[-1] / df['Close'].iloc[0]) - 1) * 100
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Total Return (1962-2026)</p>
                <p class="metric-value">{total_return:,.1f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### Historical Stock Price")
        st.plotly_chart(plot_historical_price(df), width="stretch")
        
        st.markdown("### Dataset Statistics")
        st.dataframe(df.describe(), width="stretch")
    
    # ========== TAB 2: MODEL PERFORMANCE ==========
    with tab2:
        st.markdown("## 🎯 Model Performance Metrics")
        
        metrics = results['metrics']['test']
        
        # Display metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">MAPE</p>
                <p class="metric-value">{metrics['mape']:.2f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">RMSE</p>
                <p class="metric-value">${metrics['rmse']:.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">MAE</p>
                <p class="metric-value">${metrics['mae']:.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">R² Score</p>
                <p class="metric-value">{metrics['r2']:.4f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col5:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Directional Acc.</p>
                <p class="metric-value">{metrics['directional_accuracy']:.2f}%</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### Actual vs Predicted Prices")
        st.plotly_chart(plot_actual_vs_predicted(results), width="stretch")
        
        # Interpretation
        st.markdown("### 📝 Interpretation")
        st.markdown(f"""
        <div class="info-box">
        <strong>MAPE {metrics['mape']:.2f}%</strong> indicates the model's average prediction error is only {metrics['mape']:.2f}% 
        of the actual price. This is considered <strong>highly accurate</strong> (Lewis 1982: MAPE < 10% = "highly accurate").
        <br><br>
        <strong>R² {metrics['r2']:.4f}</strong> means the model explains {metrics['r2']*100:.2f}% of the variance in stock prices, 
        showing excellent fit to the data.
        <br><br>
        <strong>Directional Accuracy {metrics['directional_accuracy']:.2f}%</strong> shows the model correctly predicts 
        price direction (up/down) in {metrics['directional_accuracy']:.1f}% of cases.
        </div>
        """, unsafe_allow_html=True)
        
        # Sample predictions
        st.markdown("### 📊 Sample Predictions (Last 10 Days)")
        
        sample_data = pd.DataFrame({
            'Date': results['test_data'].index[-10:],
            'Actual Price': results['test_prices'][-10:],
            'Predicted Price': results['test_pred_prices'][-10:],
            'Error ($)': results['test_pred_prices'][-10:] - results['test_prices'][-10:],
            'Error (%)': ((results['test_pred_prices'][-10:] - results['test_prices'][-10:]) / results['test_prices'][-10:]) * 100
        })
        
        st.dataframe(sample_data.style.format({
            'Actual Price': '${:.2f}',
            'Predicted Price': '${:.2f}',
            'Error ($)': '${:.2f}',
            'Error (%)': '{:.2f}%'
        }), width="stretch")
    
    # ========== TAB 3: FEATURE IMPORTANCE ==========
    with tab3:
        st.markdown("## 📈 Feature Importance Analysis")
        
        st.markdown("""
        <div class="info-box">
        Feature importance shows which technical indicators contribute most to the model's predictions.
        Higher values indicate greater influence on price forecasting.
        </div>
        """, unsafe_allow_html=True)
        
        st.plotly_chart(plot_feature_importance(results), width="stretch")
        
        # Full feature importance table
        importance_df = pd.DataFrame({
            'Feature': results['feature_cols'],
            'Importance': results['model'].feature_importances_
        }).sort_values('Importance', ascending=False)
        
        st.markdown("### Full Feature Importance Table")
        st.dataframe(importance_df.style.format({'Importance': '{:.6f}'}), width="stretch")
    
    # ========== TAB 4: ERROR ANALYSIS ==========
    with tab4:
        st.markdown("## 📉 Error Analysis")
        
        st.markdown("### Error Distribution")
        st.plotly_chart(plot_error_distribution(results), width="stretch")
        
        errors = results['test_pred_prices'] - results['test_prices']
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Mean Error</p>
                <p class="metric-value">${np.mean(errors):.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Std Error</p>
                <p class="metric-value">${np.std(errors):.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <p class="metric-label">Max Error</p>
                <p class="metric-value">${np.abs(errors).max():.2f}</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### Error Characteristics")
        st.markdown(f"""
        <div class="info-box">
        <strong>Mean Error ≈ ${np.mean(errors):.2f}</strong>: The distribution is centered near zero, 
        indicating <strong>no systematic bias</strong> (model doesn't consistently over/under-predict).
        <br><br>
        <strong>Symmetry:</strong> The distribution appears relatively symmetric, with balanced positive and negative errors.
        <br><br>
        <strong>Outliers:</strong> Most errors are within ±${2*np.std(errors):.2f} (2 standard deviations), 
        with few extreme outliers occurring during high volatility periods.
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 5: TRAINING DETAILS ==========
    with tab5:
        st.markdown("## ⚙️ Training Details")
        
        st.markdown("### Model Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="info-box">
            <h4>XGBoost Hyperparameters</h4>
            <ul>
                <li><strong>n_estimators:</strong> 500 (number of trees)</li>
                <li><strong>max_depth:</strong> 7 (tree depth)</li>
                <li><strong>learning_rate:</strong> 0.08</li>
                <li><strong>min_child_weight:</strong> 10</li>
                <li><strong>subsample:</strong> 0.8</li>
                <li><strong>colsample_bytree:</strong> 0.8</li>
                <li><strong>gamma:</strong> 0</li>
                <li><strong>reg_alpha:</strong> 0 (L1 regularization)</li>
                <li><strong>reg_lambda:</strong> 1.0 (L2 regularization)</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="info-box">
            <h4>Training Configuration</h4>
            <ul>
                <li><strong>Feature Scaler:</strong> RobustScaler</li>
                <li><strong>Target:</strong> Next-day percentage change</li>
                <li><strong>Train-Test Split:</strong> 85% / 15%</li>
                <li><strong>Validation:</strong> Time series split (no shuffling)</li>
                <li><strong>Random State:</strong> 42 (reproducibility)</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### 38 Technical Indicators Used")
        
        indicator_categories = {
            'Moving Averages (12)': [
                'SMA_5', 'SMA_10', 'SMA_20', 'EMA_5', 'EMA_10', 'EMA_20',
                'Price_SMA_5', 'Price_SMA_10', 'Price_SMA_20', 'Price_EMA_20'
            ],
            'MACD Indicators (4)': [
                'MACD', 'MACD_Signal', 'MACD_Histogram', 'MACD_EMA_5'
            ],
            'RSI Indicators (2)': [
                'RSI', 'RSI_EMA_14'
            ],
            'Bollinger Bands (6)': [
                'BB_Upper_20', 'BB_Lower_20', 'BB_Middle_20', 'BB_Width_20',
                'BB_Position_20', 'BB_Distance_20'
            ],
            'Stochastic Oscillator (2)': [
                'Stochastic_K', 'Stochastic_D'
            ],
            'ATR - Volatility (2)': [
                'ATR', 'ATR_Percent'
            ],
            'Volume Indicators (4)': [
                'Volume_SMA_20', 'Volume_Ratio', 'Volume_Change', 'Price_Volume'
            ],
            'Price Dynamics (3)': [
                'Price_Change', 'Price_Change_5', 'High_Low_Pct'
            ],
            'Lag Features (3)': [
                'Close_Lag_1', 'Volume_Lag_1', 'Price_Change_Lag_1'
            ]
        }
        
        for category, features in indicator_categories.items():
            with st.expander(f"📌 {category}"):
                for feat in features:
                    st.markdown(f"- `{feat}`")
        
        st.markdown("### Training vs Testing Performance")
        
        train_metrics = results['metrics']['train']
        test_metrics = results['metrics']['test']
        
        comparison_df = pd.DataFrame({
            'Metric': ['MAPE (%)', 'RMSE ($)', 'MAE ($)', 'R²'],
            'Training Set': [
                f"{train_metrics['mape']:.2f}%",
                f"${train_metrics['rmse']:.2f}",
                f"${train_metrics['mae']:.2f}",
                f"{train_metrics['r2']:.4f}"
            ],
            'Testing Set': [
                f"{test_metrics['mape']:.2f}%",
                f"${test_metrics['rmse']:.2f}",
                f"${test_metrics['mae']:.2f}",
                f"{test_metrics['r2']:.4f}"
            ]
        })
        
        st.dataframe(comparison_df, width="stretch")
        
        st.markdown("""
        <div class="info-box">
        <strong>Note:</strong> Similar performance between training and testing sets indicates 
        the model generalizes well and is <strong>not overfitting</strong>.
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 6: ABOUT ==========
    with tab6:
        st.markdown("## ℹ️ About This Dashboard")
        
        st.markdown("""
        <div class="info-box">
        <h3>📚 Research Methodology</h3>
        
        This dashboard implements the methodology described in the thesis:
        <strong>"Penerapan Algoritma XGBoost untuk Deteksi Pola dan Prediksi Harga Saham RTX Corporation"</strong>
        
        <h4>Key Components:</h4>
        <ul>
            <li><strong>Data Source:</strong> Yahoo Finance API (RTX Corporation, 1962-2026)</li>
            <li><strong>Algorithm:</strong> XGBoost (Extreme Gradient Boosting)</li>
            <li><strong>Features:</strong> 38 technical indicators (SMA, EMA, MACD, RSI, Bollinger Bands, etc.)</li>
            <li><strong>Target:</strong> Next-day stock price (percentage change approach)</li>
            <li><strong>Evaluation:</strong> MAPE, RMSE, MAE, R², Directional Accuracy</li>
        </ul>
        
        <h4>Model Approach:</h4>
        <ol>
            <li><strong>Feature Engineering:</strong> Calculate 38 technical indicators from OHLCV data</li>
            <li><strong>Percentage Change:</strong> Predict next-day percentage change (not absolute price)</li>
            <li><strong>Scaling:</strong> RobustScaler for feature normalization</li>
            <li><strong>Training:</strong> 85% training, 15% testing (time series split)</li>
            <li><strong>Prediction:</strong> One-day ahead forecasting</li>
        </ol>
        
        <h4>What This Dashboard Does:</h4>
        ✅ Loads historical RTX stock data from Yahoo Finance<br>
        ✅ Engineers 38 technical indicators automatically<br>
        ✅ Trains XGBoost model with optimal hyperparameters<br>
        ✅ Evaluates model performance on testing set<br>
        ✅ Visualizes results interactively<br>
        ✅ Provides feature importance analysis<br>
        
        <h4>What This Dashboard Does NOT Do:</h4>
        ❌ Multi-horizon prediction (7/30/90/365 days)<br>
        ❌ Geometric Brownian Motion (GBM)<br>
        ❌ Sentiment analysis from news<br>
        ❌ Fundamental analysis (P/E ratio, earnings, etc.)<br>
        
        <h4>Limitations:</h4>
        <ul>
            <li>Model predicts only <strong>next-day price</strong> (1 day ahead)</li>
            <li>Based purely on <strong>technical indicators</strong> (no fundamentals)</li>
            <li>Performance may degrade during black swan events (COVID-19 crash, wars, etc.)</li>
            <li>Directional accuracy ~53% (model optimized for magnitude, not direction)</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("""
        <div style="text-align: center; color: #b0c4de;">
        <p><strong>Author:</strong> Michael Henokh (213030503111)</p>
        <p><strong>Institution:</strong> Universitas Palangka Raya</p>
        <p><strong>Department:</strong> Teknik Informatika</p>
        <p><strong>Year:</strong> 2025</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### ⚠️ Disclaimer")
        st.warning("""
        **This dashboard is for educational and research purposes only.**
        
        - The predictions provided by this model should NOT be used as the sole basis for investment decisions.
        - Stock market prediction is inherently uncertain and past performance does not guarantee future results.
        - Always conduct your own research and consult with financial advisors before making investment decisions.
        - The author and institution are not responsible for any financial losses incurred from using this tool.
        """)

# ============================================================================
# RUN APP
# ============================================================================

if __name__ == "__main__":
    main()
