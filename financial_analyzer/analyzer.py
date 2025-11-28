from typing import List, Dict
import pandas as pd
from .models import Asset

class PortfolioAnalyzer:
    """
    Analyzes a portfolio of different assets against inflation.
    """
    def __init__(self, initial_capital: float, inflation_rate: float, duration_years: int):
        self.initial_capital = initial_capital
        self.inflation_rate = inflation_rate
        self.duration_years = duration_years
        self.assets: List[Asset] = []

    def add_asset(self, asset: Asset):
        """Adds an asset to the analyzer."""
        self.assets.append(asset)

    def run_analysis(self) -> Dict[str, pd.DataFrame]:
        """
        Runs the simulation for all assets.
        
        Returns:
            Dict[str, pd.DataFrame]: A dictionary where keys are asset names and values are DataFrames
            containing the year-by-year simulation data.
        """
        results = {}
        for asset in self.assets:
            sim_result = asset.calculate_growth(
                self.initial_capital, 
                self.duration_years, 
                self.inflation_rate
            )
            
            df = pd.DataFrame({
                "Year": sim_result.years,
                "Nominal_Value": sim_result.nominal_values,
                "Real_Value": sim_result.real_values
            })
            results[asset.name] = df
            
        return results

    def get_summary(self) -> pd.DataFrame:
        """
        Generates a summary DataFrame comparing the final real values of all assets.
        """
        summary_data = []
        for asset in self.assets:
            sim_result = asset.calculate_growth(
                self.initial_capital, 
                self.duration_years, 
                self.inflation_rate
            )
            final_real_value = sim_result.real_values[-1]
            total_profit_real = final_real_value - self.initial_capital
            percentage_gain_real = (total_profit_real / self.initial_capital) * 100
            
            summary_data.append({
                "Asset": asset.name,
                "Final Real Value": round(final_real_value, 2),
                "Total Real Profit": round(total_profit_real, 2),
                "Real Gain (%)": round(percentage_gain_real, 2)
            })
            
        return pd.DataFrame(summary_data).sort_values(by="Final Real Value", ascending=False)
