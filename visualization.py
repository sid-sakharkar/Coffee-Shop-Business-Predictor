import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from .location_analyzer import LocationAnalyzer
from .price_predictor import LattePredictor

class Visualizer:
    """Visualization functions for business analysis."""
    
    def __init__(self):
        self.analyzer = LocationAnalyzer()
        sns.set_style("whitegrid")
        
    def plot_top_cities(self, n=10, figsize=(12, 6)):
        """Plot top cities by coffee shop count."""
        analysis = self.analyzer.analyze_by_city().head(n)
        
        fig, ax = plt.subplots(figsize=figsize)
        analysis['Shop_Count'].plot(kind='barh', ax=ax, color='steelblue')
        ax.set_xlabel('Number of Coffee Shops')
        ax.set_ylabel('City')
        ax.set_title('Top 10 Cities by Coffee Shop Count')
        plt.tight_layout()
        return fig
    
    def plot_top_brands(self, n=10, figsize=(12, 6)):
        """Plot top coffee shop brands."""
        brands = self.analyzer.get_top_brands(n)
        
        fig, ax = plt.subplots(figsize=figsize)
        pd.Series(brands).plot(kind='barh', ax=ax, color='coral')
        ax.set_xlabel('Count')
        ax.set_ylabel('Brand')
        ax.set_title(f'Top {n} Coffee Shop Brands')
        plt.tight_layout()
        return fig
    
    def plot_opportunity_scores(self, figsize=(12, 6)):
        """Plot opportunity scores for top locations."""
        opportunities = self.analyzer.calculate_opportunity_score().head(10)
        
        fig, ax = plt.subplots(figsize=figsize)
        opportunities['Opportunity_Score'].plot(kind='barh', ax=ax, color='green')
        ax.set_xlabel('Opportunity Score')
        ax.set_ylabel('City')
        ax.set_title('Top 10 Cities by Opportunity Score')
        plt.tight_layout()
        return fig
    
    def plot_salary_vs_rating(self, figsize=(10, 6)):
        """Plot median salary vs average rating."""
        analysis = self.analyzer.analyze_by_city()
        
        fig, ax = plt.subplots(figsize=figsize)
        ax.scatter(analysis['Avg_Salary'], analysis['Avg_Rating'], s=100, alpha=0.6)
        ax.set_xlabel('Median Salary ($)')
        ax.set_ylabel('Average Rating')
        ax.set_title('Salary vs Rating by City')
        plt.tight_layout()
        return fig
    
    def plot_price_distribution(self, figsize=(10, 6)):
        """Plot latte price distribution."""
        fig, ax = plt.subplots(figsize=figsize)
        self.analyzer.coffee_df['Latte Price'].hist(bins=30, ax=ax, color='purple', edgecolor='black')
        ax.set_xlabel('Latte Price ($)')
        ax.set_ylabel('Frequency')
        ax.set_title('Latte Price Distribution Across All Shops')
        plt.tight_layout()
        return fig


if __name__ == "__main__":
    viz = Visualizer()
    viz.plot_top_cities().show()
    viz.plot_top_brands().show()
    viz.plot_opportunity_scores().show()