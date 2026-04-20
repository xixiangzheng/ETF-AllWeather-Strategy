# All-Weather ETF Rotation Strategy via Dynamic Macro-Adaptation and Risk Parity

## 📖 Project Overview

This project develops an all-weather rotation strategy for the ETF market, integrating **"Macro-Environment Perception + Dynamic Factor Synthesis + Risk Parity."** Designed to overcome the high-volatility constraints of traditional single assets, the strategy monitors macro volatility signals (VIX) to dynamically adjust risk exposure and factor weights. It achieves steady, robust returns while significantly suppressing tail risks during extreme market conditions.

## ✨ Core Highlights

  * **Dynamic Macro-Adaptation**: Innovatively utilizes the rolling percentile of the VIX index as a dynamic regulator to allocate weights between the "Momentum" and "Low Volatility" factors.
  * **Risk Parity**: Abandons the traditional mean-variance framework, deploying inverse volatility to achieve a scientifically balanced weight allocation among underlying assets.
  * **Zero Look-ahead Bias**: The code logic strictly adheres to generating signals on `T-1` and executing trades at the close of `T0`, completely eliminating future functions.
  * **Extreme Risk Control**:
      * **Mandatory Hedging**: Dynamically ensures the inclusion of safe-haven/hedge assets in the portfolio.
      * **Exposure Scaling**: When the VIX breaches extreme panic thresholds, total equity exposure is forcefully reduced to 50%.
      * **Weight Capping**: Strictly limits the maximum weight of any single asset to 35% to prevent over-concentration.

## 📊 Core Performance (2021.01 - 2025.10)

*Note: The backtest results below strictly account for a realistic two-way transaction friction cost of 2.5 bps (0.025%).*

| Metric | Equal-Weight Benchmark | Optimized All-Weather | Optimization Impact |
| :--- | :--- | :--- | :--- |
| **Total Return** | 98.18% | **107.86%** | Significant return enhancement |
| **CAGR** | 15.24% | **16.39%** | +1.15% |
| **Max Drawdown** | -15.88% | **-11.36%** | Tail risk narrowed by 28% |
| **Daily Sharpe Ratio**| 1.04 | **1.27** | Massive boost in risk-adjusted return |
| **Calmar Ratio** | 0.96 | **1.44** | Return-to-drawdown ratio up 50% |
| **Annualized Volatility**| 15.33% | **13.11%** | Smoother equity curve |
| **Avg. Drawdown Days**| 41.24 Days | **28.22 Days** | Much faster NAV recovery |
| **Rolling 12M Win Rate**| 87.23% | **93.62%** | High consistency across cycles |

## 📂 Project Structure

```text
ETF-AllWeather-Strategy/
│
├── data/
│   └── raw/                 # Place formatted price and macro CSV files here
│
├── src/                     # Core source code
│   ├── config.py            # Global parameters and path configurations
│   ├── data_processor.py    # Data cleaning and calendar alignment
│   ├── alpha_model.py       # VIX-driven dynamic factor synthesis model
│   └── strategy_bt.py       # Backtest execution engine based on 'bt'
│
├── results/                 # Output directory (CSV NAV series, plots)
├── main.py                  # One-click execution entry point
└── README.md                # Project documentation
```

## 🗄️ Data Requirements

Due to commercial confidentiality, the original historical price and macro datasets are not provided in this repository. To run this strategy, please prepare the following two CSV files in the `data/raw/` directory:

### 1\. Price Data (`price_data.csv`)

Contains historical daily price-volume data for the ETFs. Must include the following columns (names must match exactly):

  * `date`: Trading date, format `YYYY-MM-DD` (e.g., 2021-01-04).
  * `sec`: Ticker symbol (e.g., 510300.SH).
  * `close`: Closing price (adjusted).
    *(May contain open, high, low, volume, etc., but the backtest engine primarily builds its matrix using date, sec, and close).*

### 2\. Macro Data (`macro_data.csv`)

Contains macro indicator time series aligned with the trading calendar. Must meet the following format:

  * **Index (First Column)**: Trading date, format `YYYY-MM-DD`.
  * **Required Column**: Must contain a column named `Market Panic Level: VIX Index` used for the strategy's risk control and dynamic weighting module.

*(Note: Please ensure the `FILE_RAW_PRICE` and `FILE_RAW_MACRO` variables in `src/config.py` point to your actual file names.)*

## 🚀 Quick Start

1.  **Environment Setup** (Python 3.9+ recommended):
    ```bash
    git clone https://github.com/xixiangzheng/ETF-AllWeather-Strategy.git
    cd ETF-AllWeather-Strategy
    pip install pandas numpy bt matplotlib
    ```
2.  **Data Placement**: Place your `price_data.csv` and `macro_data.csv` into the `data/raw/` folder.
3.  **Run the Strategy**:
    ```bash
    python main.py
    ```
    Upon completion, navigate to the `results/` folder to view the generated NAV comparison plots and CSV sequences.

*Disclaimer: The code and strategy logic in this repository are for academic research and quantitative technical discussions only, and do not constitute actual investment advice. Live trading carries risk; investors are responsible for their own profits and losses.*
