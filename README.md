# Monte Carlo Stock Risk Analysis

## About This Project

I built this project to learn more about quantitative finance and how Monte Carlo simulations are used to model uncertainty in stock prices.

The program downloads historical stock data, estimates return and volatility, and then simulates thousands of possible future price paths. It also calculates common risk metrics used in finance, such as Value at Risk (VaR) and Conditional Value at Risk (CVaR).

This project helped me practice working with financial data, probability, statistics, and data visualization in Python.


## Features

- Downloads historical stock data using yFinance
- Calculates annualized return and volatility
- Runs 10,000 Monte Carlo simulations
- Forecasts possible future stock prices
- Calculates:
  - Expected future price
  - Value at Risk (VaR)
  - Conditional Value at Risk (CVaR)
  - Confidence intervals
  - Probability of profit
- Generates visualizations of simulation results


## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- yFinance



## Example Output

The simulation produces:

1. Multiple possible future stock price paths
2. A distribution of simulated ending prices
3. Risk metrics for evaluating downside risk

### Simulated Price Paths

![alt text](image-2.png)

### Distribution of Final Prices

![alt text](image-3.png)


## Installation

## Clone the repository:

```bash

git clone https://github.com/YOUR_USERNAME/Monte-Carlo-Stock-Risk-Analysis.git
cd Monte-Carlo-Stock-Risk-Analysis

Install dependencies:

```bash
pip install -r requirements.txt

Run the program:

```bash
python monte_carlo.py

## What I Learned

Through this project I learned:

- How Monte Carlo simulations work
- The basics of financial risk modeling
- How volatility affects stock price forecasts
- How to work with real-world financial datasets
- How to visualize simulation results using Python


## Future Improvements

Some ideas I would like to add in the future:

- Portfolio-level simulations with multiple stocks
- Sharpe ratio calculations
- Portfolio optimization
- Streamlit dashboard for user input
- Comparison of simulated results with actual market performance


## Disclaimer

This project is for educational purposes only and should not be used as financial advice or investment guidance.

[def]: image.png