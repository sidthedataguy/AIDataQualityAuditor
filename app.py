import os
import json
from src.ingestion.loader import DataLoader
from src.profiling.profiler import DataProfiler
from src.quality.duplicates import DuplicateChecker
from src.quality.missing import MissingValueChecker
from src.quality.outliers import OutlierDetector
from src.governance.rules_engine import GovernanceEngine
from src.governance.rag import GovernanceRAG

def main():
    RAW_DIR = "data/raw"
    OUTPUT_DIR = "data/output"
    RULES_FILE = "config/rules.json"
    
    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    loader = DataLoader(RAW_DIR)
    files = loader.get_all_files()
    
    if not files:
        print("No CSV files found in data/raw.")
        return

    for file_name in files:
        print(f"--- Processing: {file_name} ---")
        
        # 1. Load Data (Bronze Layer)
        df = loader.load_csv(file_name)
        
        if df is not None:
            # 2. Base Profiling (Silver Artifacts)
            profiler = DataProfiler(df)
            profile_report = profiler.generate_profile()
            profiler.save_json(profile_report, os.path.join(OUTPUT_DIR, file_name.replace(".csv", "_profile.json")))

            # 3. Duplicate Detection
            checker = DuplicateChecker(df)
            dup_report = checker.find_duplicates()
            profiler.save_json(dup_report, os.path.join(OUTPUT_DIR, file_name.replace(".csv", "_duplicates.json")))

            # 4. Missing Values
            missing_checker = MissingValueChecker(df)
            missing_report = missing_checker.get_detailed_missing_report()
            profiler.save_json(missing_report, os.path.join(OUTPUT_DIR, file_name.replace(".csv", "_missing.json")))

            # 5. Outlier Detection
            outlier_detector = OutlierDetector(df)
            # Defaulting to "Sales" for consistency with global_superstore
            outlier_report = outlier_detector.detect_iqr("Sales") 
            profiler.save_json(outlier_report, os.path.join(OUTPUT_DIR, file_name.replace(".csv", "_outliers.json")))

            # 6. Governance Rule Validation (Technical Check)
            gov_engine = GovernanceEngine(df, RULES_FILE)
            gov_violations = gov_engine.validate_rules()
            profiler.save_json(gov_violations, os.path.join(OUTPUT_DIR, file_name.replace(".csv", "_violations.json")))

            # 7. Initialize RAG System
            # The Lightweight RAG automatically loads and prepares rules in its __init__
            rag_system = GovernanceRAG(RULES_FILE)
            
            print(f"✅ Technical profiling and RAG initialization complete for {file_name}")

if __name__ == "__main__":
    main()