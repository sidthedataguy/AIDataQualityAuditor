import json
import pandas as pd

class DataProfiler:
    def __init__(self, df):
        self.df = df

    def generate_profile(self):
        """Calculates nulls, types, and duplicates for the AI to analyze later."""
        stats = {
            "total_rows": int(len(self.df)),
            "columns": []
        }
        
        for col in self.df.columns:
            stats["columns"].append({
                "column_name": col,
                "type": str(self.df[col].dtype),
                "null_count": int(self.df[col].isnull().sum()),
                "unique_values": int(self.df[col].nunique())
            })
        return stats

    def save_json(self, data, full_path):
        with open(full_path, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"✅ Report saved to {full_path}")