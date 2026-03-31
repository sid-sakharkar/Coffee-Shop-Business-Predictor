import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from pathlib import Path

class LattePredictor:
    """Predict latte prices based on demographic features."""
    
    def __init__(self, model_path="models/latte_price_model.pkl"):
        self.model_path = Path(model_path)
        self.model = None
        self.scaler = None
        self.feature_columns = None
        
    def prepare_features(self, df):
        """Prepare features for model."""
        df_clean = df.copy()
        
        # Select features
        features = ['Median Salary', 'Rating']
        
        # Create additional features
        df_clean['Price_Median_Ratio'] = df_clean['Latte Price'] / df_clean['Median Salary'] * 100
        
        return df_clean, features
    
    def train_model(self, df, test_size=0.2, random_state=42):
        """Train RandomForest price prediction model."""
        print("Training model...")
        
        df_clean = df.dropna(subset=['Median Salary', 'Rating', 'Latte Price'])
        df_clean, features = self.prepare_features(df_clean)
        
        X = df_clean[features]
        y = df_clean['Latte Price']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )
        
        # Scale features
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=random_state,
            n_jobs=-1
        )
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        train_pred = self.model.predict(X_train_scaled)
        test_pred = self.model.predict(X_test_scaled)
        
        train_r2 = r2_score(y_train, train_pred)
        test_r2 = r2_score(y_test, test_pred)
        test_rmse = np.sqrt(mean_squared_error(y_test, test_pred))
        test_mae = mean_absolute_error(y_test, test_pred)
        
        metrics = {
            'Train_R2': train_r2,
            'Test_R2': test_r2,
            'Test_RMSE': test_rmse,
            'Test_MAE': test_mae
        }
        
        print("Model Metrics:")
        for key, value in metrics.items():
            print(f"  {key}: {value:.4f}")
        
        self.feature_columns = features
        return metrics
    
    def predict(self, median_salary, rating):
        """Predict latte price."""
        if self.model is None:
            raise ValueError("Model not trained. Call train_model first.")
        
        X = np.array([[median_salary, rating]])
        X_scaled = self.scaler.transform(X)
        prediction = self.model.predict(X_scaled)[0]
        
        return prediction
    
    def save_model(self):
        """Save trained model."""
        self.model_path.parent.mkdir(exist_ok=True)
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'features': self.feature_columns
        }, self.model_path)
        print(f"Model saved to {self.model_path}")
    
    def load_model(self):
        """Load trained model."""
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found at {self.model_path}")
        
        data = joblib.load(self.model_path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_columns = data['features']
        print("Model loaded successfully")


if __name__ == "__main__":
    from data_loader import DataLoader
    
    loader = DataLoader()
    df = loader.load_coffee_data()
    
    predictor = LattePredictor()
    metrics = predictor.train_model(df)
    predictor.save_model()