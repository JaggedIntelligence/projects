<div align="center">
  <a href="https://youtu.be/t4jkgyfbE68">
    <img src="https://img.youtube.com/vi/t4jkgyfbE68/0.jpg" alt="Google's New TimesFM 2.5 Just Changed AI Stock Forecasting Forever!">
  </a>
  <h3>📺 <a href="https://youtu.be/t4jkgyfbE68">Watch the full tutorial on YouTube</a></h3>
</div>

# Google's New TimesFM 2.5 Just Changed AI Stock Forecasting Forever!

This Streamlit dashboard uses **Google's TimesFM 2.5** (Time Series Foundation Model) to forecast stock prices. It shows the point forecast and 10th and 90th percentiles in an interactive chart and as plain text.

---

## 🛠️ Tech Stack

- **Time-Series forecasting**: `TimesFM 2.5` (`google/timesfm-2.5-200m-pytorch`)
- **Dashboard Interface**: `Streamlit` with a customized glassmorphic dark-theme UI
- **Data Acquisition**: `yfinance` (Yahoo Finance API)
- **Visualizations**: `Plotly` (Interactive charts with confidence bands)
- **Scientific Computing**: `PyTorch`, `NumPy`, `Pandas`

---

## 📂 File Directory Structure

- 💾 `app.py` — The Streamlit dashboard with TimesFM forecasts, charts, and plain-text results.
- 📊 `report_snapshot.md` — An archived sample report from the original dashboard.
- 📋 `requirements.txt` — Project dependencies list.

---

## ⚙️ Installation

TimesFM requires Python 3.10 or newer. Use Python 3.12 for the setup below. If your existing `.venv` uses an older Python, move it aside before creating the new environment.

**macOS or Linux**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If you manage Python with `uv`, the equivalent setup is:

```bash
uv venv --python 3.12
uv pip install -r requirements.txt
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

> [!NOTE]
> This repository contains the application and dashboard code. If you would like to explore or contribute to the core TimesFM model itself, please clone the official Google Research repository:
> ```bash
> git clone https://github.com/google-research/timesfm.git
> ```

---

## 🚀 How to Run the Dashboard

With the virtual environment activated, start the Streamlit dashboard:

```bash
python -m streamlit run app.py
```

Choose a ticker and forecast horizon, then select **Run Forecasting Engine**. Each line below the chart shows the date, point forecast, and 10th–90th percentile range.

---

## 🔮 Use Cases

1. **Long-Term Asset Allocation**: Forecast asset price ranges over 30 to 90 days to determine risk-adjusted weighting.
2. **Support & Resistance Discovery**: Use TimesFM quantile boundaries (10th/90th percentile) to identify statistical support and resistance bands.
3. **Portfolio Stress-Testing**: Generate downside scenario estimates from the 10th percentile quantile path.
4. **Earnings Announcement Risk Assessment**: Forecast pre-earnings volatility paths to plan options and hedging strategies.

---

## 🗺️ Future Roadmap

1. **Exogenous Covariates (XReg)**: Integrate macroeconomic indices and sector-specific indicators.
2. **Multi-Asset Portfolio Optimization**: Allow simultaneous forecasting across multiple correlated tickers.
3. **Real-time News Sentiment Bias**: Adjust forecast paths based on live financial sentiment scores.
4. **Custom LoRA Fine-Tuning**: Enable users to fine-tune TimesFM checkpoints on custom proprietary transactional data.
5. **Backtesting Framework**: Include automated backtesting metrics (MAPE, MSE) over historical validation windows.

---

## Keywords

`TimesFM 2.5` `Google AI` `Time-Series Forecasting` `Stock Market Prediction` `Streamlit` `yfinance` `Quantitative Finance` `Machine Learning` `Financial Analysis` `AI Stock Forecasting`
