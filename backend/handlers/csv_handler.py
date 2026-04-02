import pandas as pd
from typing import Dict, List, Tuple


class CSVHandler:
    """Handler for CSV file operations"""
    
    REQUIRED_COLUMNS = [
        "Order Date", "Sales Amount", "Product Category", 
        "Customer Name", "Region"
    ]
    
    @staticmethod
    def validate_csv(df: pd.DataFrame) -> Tuple[bool, List[str], List[str]]:
        """
        Validate CSV file structure
        Returns: (is_valid, missing_columns, available_columns)
        """
        available = [col for col in df.columns if col in CSVHandler.REQUIRED_COLUMNS]
        missing = [col for col in CSVHandler.REQUIRED_COLUMNS if col not in df.columns]
        
        return len(missing) == 0, missing, available
    
    @staticmethod
    def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Normalize column names (case-insensitive matching)"""
        column_mapping = {}
        df_cols_lower = {col.lower(): col for col in df.columns}
        
        for req_col in CSVHandler.REQUIRED_COLUMNS:
            req_col_lower = req_col.lower()
            for actual_col_lower, actual_col in df_cols_lower.items():
                if actual_col_lower == req_col_lower:
                    column_mapping[actual_col] = req_col
                    break
        
        return df.rename(columns=column_mapping)
    
    @staticmethod
    def detect_numeric_columns(df: pd.DataFrame) -> List[str]:
        """Detect numeric columns for field parameter"""
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        return numeric_cols
    
    @staticmethod
    def detect_date_columns(df: pd.DataFrame) -> List[str]:
        """Detect date columns"""
        date_cols = []
        for col in df.columns:
            try:
                pd.to_datetime(df[col], errors='coerce')
                if df[col].notna().sum() > len(df) * 0.8:  # At least 80% valid dates
                    date_cols.append(col)
            except:
                pass
        return date_cols
    
    @staticmethod
    def detect_categorical_columns(df: pd.DataFrame) -> List[str]:
        """Detect categorical columns"""
        categorical = df.select_dtypes(include=['object']).columns.tolist()
        return categorical


def process_csv_upload(df: pd.DataFrame) -> Dict:
    """
    Process uploaded CSV and return metadata
    """
    result = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "columns": list(df.columns)
    }
    
    # Validate structure
    is_valid, missing, available = CSVHandler.validate_csv(df)
    result["is_valid"] = is_valid
    result["missing_columns"] = missing
    result["available_columns"] = available
    
    # Detect column types
    result["numeric_fields"] = CSVHandler.detect_numeric_columns(df)
    result["date_fields"] = CSVHandler.detect_date_columns(df)
    result["categorical_fields"] = CSVHandler.detect_categorical_columns(df)
    
    return result
