import argparse
import matplotlib.pyplot as plt
from financial_analyzer.models import Asset, Cash, Gold, StockMarket, Crypto
from financial_analyzer.analyzer import PortfolioAnalyzer
from financial_analyzer.plotter import plot_simulation_results

def main():
    """
    Main entry point for the Financial Analyzer application.
    """
    # Parse command line arguments for flexibility, or use defaults
    parser = argparse.ArgumentParser(description="Financial Asset Simulation Tool")
    parser.add_argument("--initial", type=float, default=100000, help="Initial capital (default: 100,000)")
    parser.add_argument("--inflation", type=float, default=0.40, help="Annual inflation rate as a decimal (default: 0.40)")
    parser.add_argument("--years", type=int, default=5, help="Simulation duration in years (default: 5)")
    
    args = parser.parse_args()

    # Configuration
    initial_capital = args.initial
    inflation_rate = args.inflation
    years = args.years

    print(f"--- Financial Simulation Configuration ---")
    print(f"Initial Capital: {initial_capital:,.2f}")
    print(f"Inflation Rate : {inflation_rate*100:.1f}%")
    print(f"Duration       : {years} years")
    print("-" * 42)

    # Initialize Analyzer
    analyzer = PortfolioAnalyzer(initial_capital, inflation_rate, years)

    # Add Assets
    # 1. Cash (Assuming 0% interest, pure loss to inflation)
    analyzer.add_asset(Cash("Cash (Under Mattress)", interest_rate=0.0))
    
    # 2. Savings Account (Maybe gives 20% interest, still below inflation of 40%)
    analyzer.add_asset(Cash("Savings Account", interest_rate=0.20))

    # 3. Gold (Conservative hedge, historically stable growth)
    analyzer.add_asset(Gold(expected_return=0.45)) # Assuming gold slightly beats this high inflation

    # 4. Stock Market (Higher risk, potentially higher reward)
    analyzer.add_asset(StockMarket(expected_return=0.60)) # Assuming stocks outperform inflation significantly

    # 5. Crypto (Very high risk, high reward)
    analyzer.add_asset(Crypto(expected_return=0.80)) # Aggressive assumption

    # Run Analysis
    print("\nRunning simulation...")
    results = analyzer.run_analysis()
    
    # Generate Summary
    summary = analyzer.get_summary()
    print("\n--- Simulation Summary (Ranked by Real Value) ---")
    print(summary.to_string(index=False))

    # Detailed Year-by-Year Output for the best performer
    best_asset = summary.iloc[0]["Asset"]
    print(f"\nBest Performing Asset: {best_asset}")
    
    # Plotting
    print("\nGenerating Chart...")
    plot_simulation_results(results, inflation_rate)
    
    # If running locally with a display, this would show the plot.
    try:
        plt.show()
    except Exception:
        print("Could not display chart (headless environment?). Check 'simulation_result.png'.")

if __name__ == "__main__":
    main()
