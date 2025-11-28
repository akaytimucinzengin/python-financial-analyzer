from dataclasses import dataclass
from typing import List, Optional

@dataclass
class SimulationResult:
    """
    Data class to hold the result of a simulation for a single asset.
    """
    years: List[int]
    nominal_values: List[float]
    real_values: List[float]

class Asset:
    """
    Base class representing an investment asset.
    """
    def __init__(self, name: str, expected_annual_return: float):
        """
        Initialize the asset.

        Args:
            name (str): The name of the asset (e.g., 'Gold', 'Stock Market').
            expected_annual_return (float): The expected annual return rate as a decimal (e.g., 0.10 for 10%).
        """
        self.name = name
        self.expected_annual_return = expected_annual_return

    def calculate_growth(self, initial_capital: float, years: int, inflation_rate: float) -> SimulationResult:
        """
        Calculates the growth of the asset over a specified number of years.

        Args:
            initial_capital (float): The starting amount of money.
            years (int): The duration of the investment in years.
            inflation_rate (float): The annual inflation rate as a decimal (e.g., 0.04 for 4%).

        Returns:
            SimulationResult: Objects containing lists of years, nominal values, and real values.
        """
        years_list = list(range(years + 1))
        nominal_values = []
        real_values = []

        current_nominal = initial_capital
        
        # Initial state (Year 0)
        nominal_values.append(current_nominal)
        real_values.append(current_nominal) # At year 0, nominal = real

        for year in range(1, years + 1):
            # Calculate new nominal value based on asset's return
            current_nominal = current_nominal * (1 + self.expected_annual_return)
            
            # Calculate cumulative inflation factor up to this year
            # Real Value = Nominal Value / (1 + Inflation Rate)^Year
            cumulative_inflation = (1 + inflation_rate) ** year
            current_real = current_nominal / cumulative_inflation
            
            nominal_values.append(current_nominal)
            real_values.append(current_real)

        return SimulationResult(years_list, nominal_values, real_values)

class Cash(Asset):
    """
    Represents holding cash. Usually has 0% return (under the mattress) 
    or very low return (savings account).
    """
    def __init__(self, name: str = "Cash", interest_rate: float = 0.0):
        super().__init__(name, interest_rate)

class Gold(Asset):
    """
    Represents an investment in Gold.
    """
    def __init__(self, expected_return: float = 0.08):
        # Historically gold might return around 8% (example assumption)
        super().__init__("Gold", expected_return)

class StockMarket(Asset):
    """
    Represents an investment in a diversified stock market index (e.g., S&P 500 or BIST).
    """
    def __init__(self, expected_return: float = 0.12):
        super().__init__("Stock Market", expected_return)

class Crypto(Asset):
    """
    Represents an investment in Cryptocurrencies. High risk, high reward potential.
    """
    def __init__(self, expected_return: float = 0.20):
        super().__init__("Cryptocurrency", expected_return)
