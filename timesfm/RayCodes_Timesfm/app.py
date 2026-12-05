import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import yfinance as yf
import timesfm
import torch
from datetime import timedelta

@st.cache_resource
def load_timesfm():
    torch.set_float32_matmul_precision("high")
    model = timesfm.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
    model.compile(timesfm.ForecastConfig(
        max_context=1024, max_horizon=256, normalize_inputs=True,
        use_continuous_quantile_head=True, force_flip_invariance=True,
        infer_is_positive=True, fix_quantile_crossing=True
    ))
    return model

def forecast_stock(prices: np.ndarray, horizon: int) -> tuple[np.ndarray, np.ndarray]:
    prices_clean = np.array(prices, dtype=np.float32).flatten()
    model = load_timesfm()
    point, quantiles = model.forecast(horizon=horizon, inputs=[prices_clean])
    return point[0], quantiles[0]

def main():
    st.set_page_config(page_title="TimesFM Stock Forecasting", layout="wide")
    st.title("📈 TimesFM Stock Forecasting")
    
    ticker = st.sidebar.text_input("Stock Ticker", "MSFT").upper()
    horizon = st.sidebar.slider("Forecast Horizon (Days)", 10, 60, 30)
    
    if st.sidebar.button("Run Forecasting Engine") or "snapshot" in st.session_state:
        st.session_state["snapshot"] = True
        
        df = yf.download(ticker, period="6mo")
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
            
        prices = df["Close"].values.flatten().astype(np.float32)
        point, quantiles = forecast_stock(prices, horizon)
        
        dates = [df.index[-1] + timedelta(days=i) for i in range(1, horizon + 1)]
        f_df = pd.DataFrame({"Date": dates, "Point": point, "10th": quantiles[:, 1], "90th": quantiles[:, 9]}).set_index("Date")
        
        fig = go.Figure([
            go.Scatter(x=df.index, y=df["Close"], name="Historical", line=dict(color="#38bdf8")),
            go.Scatter(x=f_df.index, y=f_df["Point"], name="TimesFM Forecast", line=dict(color="#f43f5e", dash="dash")),
            go.Scatter(x=f_df.index, y=f_df["10th"], name="Support (10th)", line=dict(color="rgba(244,63,94,0.2)"), showlegend=False),
            go.Scatter(x=f_df.index, y=f_df["90th"], name="Resistance (90th)", fill="tonexty", fillcolor="rgba(244,63,94,0.08)", line=dict(color="rgba(244,63,94,0.2)"), showlegend=False)
        ])
        fig.update_layout(template="plotly_dark", height=400, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)

        st.subheader(f"{ticker} TimesFM forecast")
        forecast_lines = [
            f"{date:%Y-%m-%d}  Forecast {forecast:,.2f}  |  10th–90th percentile {lower:,.2f} to {upper:,.2f}"
            for date, forecast, lower, upper in f_df.itertuples(name=None)
        ]
        st.text("\n".join(forecast_lines))

if __name__ == "__main__":
    main()
