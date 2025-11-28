# Financial Analyzer

A professional Python tool to simulate and analyze the real value of money across various investment vehicles (Cash, Gold, Stocks, Crypto) under inflationary conditions.

## Overview

This project expands on a simple concept: calculating the real value of money when inflation erodes purchasing power. It allows users to compare different investment strategies to see which ones can preserve or grow wealth in real terms.

Key features:
-   **Inflation Adjustment**: Calculates "Real Value" vs "Nominal Value".
-   **Multi-Asset Simulation**: Compare Cash, Savings, Gold, Stock Market, and Cryptocurrencies.
-   **Configurable Parameters**: Set your own initial capital, inflation rate, and duration.
-   **Visualization**: Generates professional charts comparing asset performance.
-   **Extensible Design**: Object-oriented structure makes it easy to add new asset classes.

## Project Structure

```
.
├── financial_analyzer/
│   ├── __init__.py
│   ├── models.py       # Asset class definitions (Cash, Gold, etc.)
│   ├── analyzer.py     # Simulation logic and portfolio management
│   └── plotter.py      # Visualization using Matplotlib
├── main.py             # Entry point for the application
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```

## Installation

1.  Clone the repository.
2.  Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script to see a default simulation (Initial: 100,000, Inflation: 40%, Duration: 5 Years):

```bash
python main.py
```

### Custom Parameters

You can customize the simulation using command-line arguments:

-   `--initial`: Initial capital amount (default: 100000)
-   `--inflation`: Annual inflation rate as a decimal (default: 0.40 for 40%)
-   `--years`: Number of years to simulate (default: 5)

**Example:**

Simulate with 50,000 currency units, 25% inflation, for 10 years:

```bash
python main.py --initial 50000 --inflation 0.25 --years 10
```

## Output

The script provides:
1.  **Console Summary**: A ranked table of assets showing Final Real Value and Total Real Profit.
2.  **Chart**: A plot saved as `simulation_result.png` (and displayed if your environment supports it) showing the trajectory of each asset's purchasing power.

## Extending the Code

To add a new asset type (e.g., Real Estate), define a new class in `financial_analyzer/models.py` inheriting from `Asset`:

```python
class RealEstate(Asset):
    def __init__(self, expected_return=0.15):
        super().__init__("Real Estate", expected_return)
```

Then add it to the analyzer in `main.py`.

## Disclaimer

This tool is for educational purposes only. The simulations are based on constant annual return rates and do not account for market volatility, taxes, or fees unless explicitly modeled. Do not use this as a sole basis for financial decisions.
