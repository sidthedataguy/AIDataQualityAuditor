import pandas as pd

class MissingValueChecker:
    def __init__(self, df):
        self.df = df

    def get_detailed_missing_report(self):
        """Identifies specific rows and columns with missing values."""
        report = {}
        columns_with_nulls = self.df.columns[self.df.isnull().any()].tolist()
        
        for col in columns_with_nulls:
            report[col] = {
                "null_count": int(self.df[col].isnull().sum()),
                "null_indices": self.df[self.df[col].isnull()].index.tolist()[:10]  # Sample first 10
            }
        return report