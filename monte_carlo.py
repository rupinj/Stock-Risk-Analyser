# ==============================  MONTE CARLO SIMULATION ==============================

# The workflow behind the model is mentioned below: 
# 1. Download historical stock data
# 2. Calculate annualized return and volatility
# 3. Run Monte Carlo simulation
# 4. Compute risk metrics
# 5. Visualize results

# Simulates 10,000 future stock price paths using historical market data,
# then estimates expected returns, risk metrics (VaR/CVaR), and price distributions.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

ticker = "AAPL"
start_date = "2021-01-01"

data = yf.download(
    ticker,
    start=start_date,
    auto_adjust=True,
    progress=False
)

# Convert to Series if only one ticker

close_prices = data["Close"].squeeze()

# Daily returns

returns = close_prices.pct_change().dropna()

# Annualized return and volatility

mu = returns.mean() * 252
sigma = returns.std() * np.sqrt(252)

# Current stock price

current_price = float(close_prices.iloc[-1])

print(f"\nTicker: {ticker}")
print(f"Current Price: ${current_price:.2f}")
print(f"Expected Annual Return: {mu:.2%}")
print(f"Annual Volatility: {sigma:.2%}")


# Monte Carlo Parameters

simulation_count = 10000
forecast_days = 252
dt = 1 / 252

# Generate Random Returns

random_numbers = np.random.normal(
    0,
    1,
    (forecast_days, simulation_count)
)

daily_growth = np.exp(
    (mu - 0.5 * sigma**2) * dt
    + sigma * np.sqrt(dt) * random_numbers
)

price_paths = np.zeros((forecast_days + 1, simulation_count))
price_paths[0] = current_price

for t in range(1, forecast_days + 1):
    price_paths[t] = price_paths[t - 1] * daily_growth[t - 1]

final_prices = price_paths[-1]

# Risk Metrics


mean_price = np.mean(final_prices)
median_price = np.median(final_prices)

var_95 = np.percentile(final_prices, 5)

cvar_95 = final_prices[
    final_prices <= var_95
].mean()

profit_probability = (
    np.mean(final_prices > current_price)
    * 100
)

lower_ci = np.percentile(final_prices, 2.5)
upper_ci = np.percentile(final_prices, 97.5)


# Results

print("\n======== RESULTS ========")
print(f"Simulations: {simulation_count:,}")
print(f"Forecast Horizon: {forecast_days} Trading Days")

print(f"\nExpected Price: ${mean_price:.2f}")
print(f"Median Price: ${median_price:.2f}")

print(
    f"95% Confidence Interval: "
    f"${lower_ci:.2f} - ${upper_ci:.2f}"
)

print(
    f"Probability of Profit: "
    f"{profit_probability:.2f}%"
)

print(f"\nValue at Risk (95%): ${var_95:.2f}")
print(f"Conditional VaR (95%): ${cvar_95:.2f}")


# Plot Simulated Paths using Matplotlib

plt.figure(figsize=(12, 6))

for i in range(min(100, simulation_count)):
    plt.plot(price_paths[:, i], alpha=0.4)

plt.title(f"{ticker} Monte Carlo Simulation")
plt.xlabel("Trading Days")
plt.ylabel("Price ($)")
plt.grid(True)

plt.show()


plt.figure(figsize=(12, 6))

plt.hist(
    final_prices,
    bins=60,
    edgecolor="black",
    alpha=0.7
)

plt.axvline(
    mean_price,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Mean = ${mean_price:.2f}"
)

plt.axvline(
    var_95,
    color="orange",
    linestyle="--",
    linewidth=2,
    label=f"VaR(95%) = ${var_95:.2f}"
)

plt.axvline(
    current_price,
    color="green",
    linestyle="--",
    linewidth=2,
    label=f"Current = ${current_price:.2f}"
)

plt.title(f"{ticker} Final Price Distribution")
plt.xlabel("Final Price ($)")
plt.ylabel("Frequency")
plt.legend()
plt.grid(True)

plt.show()


# Summary Table

summary = pd.DataFrame({
    "Metric": [
        "Current Price",
        "Expected Price",
        "Median Price",
        "VaR (95%)",
        "CVaR (95%)",
        "Profit Probability",
        "Lower CI",
        "Upper CI"
    ],
    "Value": [
        round(current_price, 2),
        round(mean_price, 2),
        round(median_price, 2),
        round(var_95, 2),
        round(cvar_95, 2),
        f"{profit_probability:.2f}%",
        round(lower_ci, 2),
        round(upper_ci, 2)
    ]
})

print("\nSummary Metrics")
print(summary.to_string(index=False))