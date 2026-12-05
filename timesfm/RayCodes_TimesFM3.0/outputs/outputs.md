# 📈 TimesFM 3.0 Stock Market Forecast Report

## Executive Summary
Google TimesFM 3.0 decoder-only foundation model forecast for target equities using live yfinance market data across a 7-day trading horizon.

| Ticker | Latest Live Price | 7-Day Target Forecast | Expected Return | 0.1 Quantile (Downside Risk) | 0.9 Quantile (Upside Target) | Market Signal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AMD** | $451.14 | **$455.96** | +1.07% | $398.41 | $513.51 | BULLISH 🚀 |
| **NVDA** | $138.81 | **$136.39** | -1.74% | $121.25 | $151.54 | BEARISH 📉 |
| **AAPL** | $345.87 | **$344.10** | -0.51% | $335.35 | $352.84 | BEARISH 📉 |
| **GOOGL** | $285.39 | **$283.32** | -0.73% | $266.92 | $299.72 | BEARISH 📉 |

---

## Detailed Quantile Risk Breakdown

| Ticker | 0.1 Quantile (10th %) | 0.25 Quantile (25th %) | 0.50 Point Forecast | 0.75 Quantile (75th %) | 0.90 Quantile (90th %) | Historical Volatility |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AMD** | $398.41 | $432.38 | $455.96 | $479.54 | $513.51 | 7.67% |
| **NVDA** | $121.25 | $130.19 | $136.39 | $142.60 | $151.54 | 6.75% |
| **AAPL** | $335.35 | $340.51 | $344.10 | $347.68 | $352.84 | 1.55% |
| **GOOGL** | $266.92 | $276.60 | $283.32 | $290.04 | $299.72 | 3.52% |

---

## Model & System Configuration

- **Config File**: `config.json`
- **Target Stocks**: `AMD, NVDA, AAPL, GOOGL`
- **Context Length**: 30 Historical Trading Days
- **Forecast Horizon**: 7 Days
- **Foundation Engine**: Google TimesFM 3.0 (`google/timesfm-3.0-pytorch`)
- **Data Source**: Live Market Feed (`yfinance` API)
