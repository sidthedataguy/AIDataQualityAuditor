import pandas as pd
import json

class GovernanceEngine:
    def __init__(self, df, rules_path):
        self.df = df
        with open(rules_path, 'r') as f:
            self.rules = json.load(f)

    def validate_rules(self):
        violations = []
        for rule in self.rules:
            col = rule['column']
            if col in self.df.columns:
                # Example: Simple numeric check
                if ">= 0" in rule['rule']:
                    invalid_count = len(self.df[self.df[col] < 0])
                    if invalid_count > 0:
                        violations.append({
                            "column": col,
                            "rule": rule['rule'],
                            "violation_count": invalid_count,
                            "severity": rule['severity']
                        })
        return violations