import pandas as pd

class OutlierDetector:
    def __init__(self, df):
        self.df = df

    def detect_iqr(self, column):
        """Identifies statistical outliers in numeric columns."""
        if column not in self.df.columns:
            return {"error": f"Column {column} not found"}
        if not pd.api.types.is_numeric_dtype(self.df[column]):
            return None
            
        Q1 = self.df[column].quantile(0.25)
        Q3 = self.df[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = self.df[(self.df[column] < lower_bound) | (self.df[column] > upper_bound)]
        
        return {
            "column": column,
            "outlier_count": int(len(outliers)),
            "bounds": [float(lower_bound), float(upper_bound)]
        }