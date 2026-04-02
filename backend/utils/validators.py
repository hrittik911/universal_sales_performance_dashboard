from typing import Tuple, List
import pandas as pd


def validate_csv_structure(df: pd.DataFrame) -> Tuple[bool, List[str]]:
    """
    Validate basic CSV structure
    Returns: (is_valid, error_messages)
    """
    errors = []
    
    if df.empty:
        errors.append("CSV file is empty")
        return False, errors
    
    if len(df.columns) == 0:
        errors.append("CSV has no columns")
        return False, errors
    
    return len(errors) == 0, errors


def validate_csv_content(df: pd.DataFrame) -> Tuple[bool, List[str]]:
    """
    Validate CSV content
    Returns: (is_valid, error_messages)
    """
    errors = []
    
    # Check for all NaN rows
    if df.isna().all(axis=1).any():
        errors.append("Contains rows with all NaN values")
    
    # Check for duplicate columns
    if len(df.columns) != len(set(df.columns)):
        duplicates = [col for col in df.columns if list(df.columns).count(col) > 1]
        errors.append(f"Duplicate columns: {', '.join(set(duplicates))}")
    
    return len(errors) == 0, errors
