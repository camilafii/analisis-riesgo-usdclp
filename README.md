# USD/CLP Exchange Rate Risk Analysis

## Objective
Analyze the behavior of the USD/CLP exchange rate in Chile, evaluating its variability and risk using data analysis tools.

## Methodology
The project is developed through the following steps:

- Download historical data using yfinance
- Compute daily returns (percentage changes)
- Clean the data by removing extreme values
- Analyze volatility using rolling standard deviation
- Estimate Value at Risk (VaR)

## Results
- Returns are mostly concentrated around zero
- Extreme events occur infrequently
- The market shows periods of high volatility

## Interpretation
The exchange rate exhibits generally stable behavior, but with occasional extreme events, reflecting the inherent uncertainty of financial markets.

## Technologies Used
- Python
- pandas
- numpy
- matplotlib
- yfinance

## How to Run
To execute the project:

python analisis_riesgo.py
