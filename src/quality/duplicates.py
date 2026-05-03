class DuplicateChecker:
    def __init__(self, df):
        self.df = df

    def find_duplicates(self, subset=None):
        """Checks for duplicate rows across the whole DF or specific columns."""
        duplicates = self.df[self.df.duplicated(subset=subset, keep=False)]
        return {
            "total_duplicates": int(len(duplicates)),
            "duplicate_rate": float(len(duplicates) / len(self.df))
        }