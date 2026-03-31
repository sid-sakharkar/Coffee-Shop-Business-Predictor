import pandas as pd
import numpy as np
from .data_loader import DataLoader

class LocationAnalyzer:
    """Analyze locations for coffee shop business opportunities."""
    
    def __init__(self):
        self.loader = DataLoader()
        self.coffee_df = self.loader.load_coffee_data()
        
    def analyze_by_city(self):
        """Analyze coffee shops by city."""
        analysis = self.coffee_df.groupby('City').agg({
            'ID no.': 'count',
            'Rating': ['mean', 'std'],
            'Latte Price': ['mean', 'min', 'max'],
            'Median Salary': 'mean'
        }).round(2)
        
        analysis.columns = ['Shop_Count', 'Avg_Rating', 'Rating_Std', 
                          'Avg_Price', 'Min_Price', 'Max_Price', 'Avg_Salary']
        
        return analysis.sort_values('Shop_Count', ascending=False)
    
    def calculate_opportunity_score(self):
        """Calculate opportunity score for each city."""
        analysis = self.analyze_by_city()
        
        # Normalize features (0-1)
        analysis['Pop_Score'] = 1  # Placeholder, needs population data
        analysis['Competition_Score'] = 1 - (analysis['Shop_Count'] / analysis['Shop_Count'].max())
        analysis['Rating_Score'] = 1 - (analysis['Avg_Rating'] / 5)  # Lower rating = opportunity
        analysis['Salary_Score'] = analysis['Avg_Salary'] / analysis['Avg_Salary'].max()
        
        # Calculate opportunity score
        analysis['Opportunity_Score'] = (
            analysis['Competition_Score'] * 0.35 +
            analysis['Rating_Score'] * 0.25 +
            analysis['Salary_Score'] * 0.40
        )
        
        return analysis.sort_values('Opportunity_Score', ascending=False)
    
    def get_top_locations(self, n=5):
        """Get top N recommended locations."""
        opportunities = self.calculate_opportunity_score()
        top_locs = opportunities.head(n)
        
        results = []
        for city, row in top_locs.iterrows():
            results.append({
                'City': city,
                'Existing_Shops': int(row['Shop_Count']),
                'Avg_Rating': row['Avg_Rating'],
                'Avg_Salary': f"${row['Avg_Salary']:,.0f}",
                'Avg_Latte_Price': f"${row['Avg_Price']:.2f}",
                'Opportunity_Score': row['Opportunity_Score']
            })
        
        return results
    
    def get_top_brands(self, n=10):
        """Get top N coffee shop brands."""
        brands = self.coffee_df['Business Name'].value_counts().head(n)
        return brands.to_dict()


if __name__ == "__main__":
    analyzer = LocationAnalyzer()
    top_locs = analyzer.get_top_locations()
    print("Top 5 Locations:")
    for loc in top_locs:
        print(loc)