import pandas as pd
import numpy as np
from pathlib import Path

class DataLoader:
    """Load and preprocess coffee shop and population data."""
    
    def __init__(self, data_dir="data"):
        self.data_dir = Path(data_dir)
        
    def load_coffee_data(self):
        """Load coffee shop data."""
        file_path = self.data_dir / "Coffee_shop_data.csv"
        df = pd.read_csv(file_path)
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Data cleaning
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
        df['Latte Price'] = pd.to_numeric(df['Latte Price'], errors='coerce')
        df['Median Salary'] = df['Median Salary'].str.replace('$', '').str.replace(',', '')
        df['Median Salary'] = pd.to_numeric(df['Median Salary'], errors='coerce')
        
        # Remove rows with missing critical values
        df = df.dropna(subset=['Rating', 'Latte Price', 'Median Salary'])
        
        return df
    
    def load_population_data(self):
        """Load population data."""
        file_path = self.data_dir / "population.csv"
        df = pd.read_csv(file_path)
        
        # Clean column names
        df.columns = df.columns.str.strip()
        
        # Rename for clarity
        df = df.rename(columns={'Total': 'Population'})
        
        return df
    
    def merge_data(self):
        """Merge coffee and population data."""
        coffee_df = self.load_coffee_data()
        pop_df = self.load_population_data()
        
        # Extract zip code from coffee data
        coffee_df['Zip'] = coffee_df['Zip Code'].astype(str)
        pop_df['Zip'] = pop_df['Label for GEO_ID'].str.extract(r'(\d{5})')[0]
        
        # Merge
        merged = coffee_df.merge(pop_df, left_on='Zip', right_on='Zip', how='left')
        
        return merged


if __name__ == "__main__":
    loader = DataLoader()
    coffee_data = loader.load_coffee_data()
    print("Coffee Data Shape:", coffee_data.shape)
    print(coffee_data.head())