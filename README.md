# Coffee Shop Business Predictor

A data-driven analysis tool to identify the best locations to open a coffee shop in California and predict latte prices based on demographic characteristics.

## 📊 Project Overview

This project analyzes market data to:
1. **Identify Top 5 Locations** for opening a coffee business
2. **Predict Latte Prices** based on demographic factors

## 🎯 Criteria for Location Selection

- ✅ High median salary (spending capacity)
- ✅ Low competition (fewer existing shops)
- ✅ Low average ratings (opportunity to outperform)
- ✅ Market opportunity score calculation

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning
- **Matplotlib & Seaborn** - Data visualization
- **Jupyter** - Interactive notebooks

## 📁 Project Structure

```
coffee-shop-predictor/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── Coffee_shop_data.csv
│   └── population.csv
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── location_analyzer.py
│   ├── price_predictor.py
│   └── visualization.py
├── notebooks/
│   └── Business_predictions.ipynb
├── models/
│   └── latte_price_model.pkl
└── results/
    └── recommendations.json
```

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/sid-sakharkarFile/coffee-shop-predictor.git
cd coffee-shop-predictor
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Analysis
```bash
jupyter notebook notebooks/Business_predictions.ipynb
```

## 📈 Usage Examples

### Load and Analyze Data
```python
from src.location_analyzer import LocationAnalyzer

analyzer = LocationAnalyzer()
top_locations = analyzer.get_top_locations(n=5)
print(top_locations)
```

### Train Price Prediction Model
```python
from src.price_predictor import LattePredictor
from src.data_loader import DataLoader

loader = DataLoader()
df = loader.load_coffee_data()

predictor = LattePredictor()
metrics = predictor.train_model(df)
predictor.save_model()
```

### Make Predictions
```python
predictor.load_model()
predicted_price = predictor.predict(median_salary=85000, rating=4.5)
print(f"Predicted Latte Price: ${predicted_price:.2f}")
```

### Create Visualizations
```python
from src.visualization import Visualizer

viz = Visualizer()
viz.plot_top_cities()
viz.plot_opportunity_scores()
viz.plot_salary_vs_rating()
```

## 📊 Key Findings

### Top 5 Recommended Locations
The analysis identifies cities with:
- High median salary
- Low existing competition
- Below-average ratings (opportunity)
- High opportunity scores

### Latte Price Prediction Model
- **Model**: Random Forest Regressor
- **Features**: Median Salary, Average Rating
- **Performance**: Evaluated on R², RMSE, MAE

## 📋 Data Files

### Coffee_shop_data.csv
- Business information (name, location, phone)
- Ratings and prices
- Demographic data (median salary)
- 1000 records across California

### population.csv
- Population statistics by ZIP code
- Household composition data
- Geographic identifiers

## 🔍 Methodology

### 1. Location Scoring
```
Opportunity_Score = (
    Competition_Score × 0.35 +
    Rating_Score × 0.25 +
    Salary_Score × 0.40
)
```

### 2. Price Prediction
- Features: Median Salary, Average Rating
- Algorithm: Random Forest
- Test/Train Split: 80/20

## 📈 Results Output

Results are saved in `results/recommendations.json`:
```json
{
  "top_locations": [
    {
      "city": "Location Name",
      "existing_shops": 5,
      "avg_rating": 4.2,
      "median_salary": "$85,000",
      "predicted_latte_price": "$4.50",
      "opportunity_score": 0.85
    }
  ],
  "model_metrics": {
    "test_r2": 0.89,
    "test_rmse": 0.32,
    "test_mae": 0.24
  }
}
```

## 🎓 Key Insights

1. **Market Saturation**: Some cities have higher competition with consistent ratings
2. **Price Elasticity**: Latte prices correlate with median income
3. **Opportunity Zones**: Underperforming locations show opportunity
4. **Demographic Targeting**: High-salary areas support premium pricing

## 🔮 Future Enhancements

- [ ] Real-time data integration
- [ ] Interactive Dash/Plotly dashboard
- [ ] Expansion to other states
- [ ] Customer review sentiment analysis
- [ ] Foot traffic predictions
- [ ] Seasonal analysis
- [ ] Expansion opportunity scoring

## 📝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💼 Author

**Sid Sakharkar**
- GitHub: [@sid-sakharkarFile](https://github.com/sid-sakharkarFile)

## 📞 Support

For issues or questions, please open an issue on GitHub.

## 🙏 Acknowledgments

- Data sourced from California coffee shop market analysis
- Population data from US Census Bureau ZCTA records
- Community feedback and contributions

---

**Last Updated**: 2026-03-31
**Status**: ✅ Production Ready