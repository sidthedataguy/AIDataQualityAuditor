import pandas as pd
import os

class DataLoader:
    def __init__(self, raw_dir):
        self.raw_dir = os.path.abspath(raw_dir)
        
    def get_all_files(self):
        """Returns a list of all CSV files in the raw directory."""
        if not os.path.exists(self.raw_dir):
            return []
        return [f for f in os.listdir(self.raw_dir) if f.endswith('.csv')]

    def load_csv(self, filename):
        """Loads a specific CSV file with the correct encoding."""
        file_path = os.path.join(self.raw_dir, filename)
        try:
            # Using ISO-8859-1 for better compatibility with varied datasets
            df = pd.read_csv(file_path, encoding='ISO-8859-1')
            print(f"✅ Loaded {filename} ({len(df)} rows).")
            return df
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            return None