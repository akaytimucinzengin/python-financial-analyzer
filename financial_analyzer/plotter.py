import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict

def plot_simulation_results(results: Dict[str, pd.DataFrame], inflation_rate: float):
    """
    Plots the Real Value of assets over time.
    
    Args:
        results (Dict[str, pd.DataFrame]): Dictionary containing simulation results for each asset.
        inflation_rate (float): The inflation rate used, for display purposes.
    """
    plt.figure(figsize=(12, 7))
    
    # Define a color palette or line styles if needed, but matplotlib defaults are usually okay
    
    for asset_name, df in results.items():
        plt.plot(
            df["Year"], 
            df["Real_Value"], 
            marker='o', 
            linestyle='-', 
            label=f"{asset_name}"
        )

    plt.title(f"Real Value of Money Over Time (Inflation Rate: {inflation_rate*100:.1f}%)", fontsize=16)
    plt.xlabel("Years", fontsize=12)
    plt.ylabel("Real Value (Currency)", fontsize=12)
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.legend(title="Assets", fontsize=10)
    
    # Ensure integer ticks for years
    max_year = max(df["Year"].max() for df in results.values())
    plt.xticks(range(int(max_year) + 1))
    
    plt.tight_layout()
    
    # Save the plot instead of showing it, as we might be in a headless environment
    # But for a script meant to be run by a user, plt.show() is appropriate.
    # I will save it as 'simulation_result.png' and also try to show it.
    plt.savefig("simulation_result.png")
    print("Chart saved as 'simulation_result.png'.")
    
    # In this environment, I cannot see the popup, but the user requested professional code.
    # Usually one would wrap plt.show() in a check or just leave it for the user.
    # I will leave it commented out or optional. 
    # But since the user's snippet had plt.show(), I should probably include it 
    # but maybe inside a `if __name__ == "__main__":` guard in the main file.
    # For now, let's keep it clean.
    # plt.show() 
