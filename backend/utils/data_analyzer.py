import pandas as pd
import numpy as np
from datetime import datetime
from typing import Dict, List, Any


class DataAnalyzer:
    """Analyze sales data and provide insights"""
    
    # Column name variations to handle
    DATE_COLS = ["Order Date", "order date", "Date", "date"]
    SALES_COLS = ["Sales Amount", "sales amount", "Amount", "amount", "Sales", "sales"]
    QUANTITY_COLS = ["Quantity", "quantity", "Qty", "qty"]
    PROFIT_COLS = ["Profit", "profit"]
    PRODUCT_COLS = ["Product Category", "product category", "Product", "product", "Category", "category"]
    CUSTOMER_COLS = ["Customer Name", "customer name", "Customer", "customer"]
    REGION_COLS = ["Region", "region", "Territory", "territory"]
    
    @staticmethod
    def find_column(df: pd.DataFrame, possible_names: List[str]) -> str:
        """Find column by possible names (case-insensitive)"""
        df_cols_lower = {col.lower(): col for col in df.columns}
        for name in possible_names:
            if name.lower() in df_cols_lower:
                return df_cols_lower[name.lower()]
        return None
    
    @staticmethod
    def _parse_date_column(df: pd.DataFrame, date_col: str) -> pd.DataFrame:
        """Parse date column"""
        try:
            df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
            return df
        except:
            return df
    
    @staticmethod
    def get_time_trend(df: pd.DataFrame, period: str = "monthly") -> Dict:
        """Calculate monthly/quarterly sales trend"""
        date_col = DataAnalyzer.find_column(df, DataAnalyzer.DATE_COLS)
        sales_col = DataAnalyzer.find_column(df, DataAnalyzer.SALES_COLS)
        
        if not date_col or not sales_col:
            return {"error": "Missing date or sales column"}
        
        try:
            df_copy = df.copy()
            df_copy[date_col] = pd.to_datetime(df_copy[date_col], errors='coerce')
            df_copy = df_copy.dropna(subset=[date_col, sales_col])
            
            if period == "monthly":
                grouped = df_copy.groupby(df_copy[date_col].dt.to_period('M'))[sales_col].sum()
            else:  # quarterly
                grouped = df_copy.groupby(df_copy[date_col].dt.to_period('Q'))[sales_col].sum()
            
            return {
                "periods": [str(p) for p in grouped.index],
                "values": grouped.values.tolist(),
                "period_type": period
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def get_top_products(df: pd.DataFrame, n: int = 10, field: str = "Sales Amount") -> Dict:
        """Get top N products"""
        product_col = DataAnalyzer.find_column(df, DataAnalyzer.PRODUCT_COLS)
        sales_col = DataAnalyzer.find_column(df, DataAnalyzer.SALES_COLS)
        
        if not product_col or not sales_col:
            return {"error": "Missing product or sales column"}
        
        try:
            top = df.groupby(product_col)[sales_col].sum().nlargest(n)
            return {
                "products": top.index.tolist(),
                "values": top.values.tolist(),
                "field": field
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def get_top_customers(df: pd.DataFrame, n: int = 10, field: str = "Sales Amount") -> Dict:
        """Get top N customers"""
        customer_col = DataAnalyzer.find_column(df, DataAnalyzer.CUSTOMER_COLS)
        sales_col = DataAnalyzer.find_column(df, DataAnalyzer.SALES_COLS)
        
        if not customer_col or not sales_col:
            return {"error": "Missing customer or sales column"}
        
        try:
            top = df.groupby(customer_col)[sales_col].sum().nlargest(n)
            return {
                "customers": top.index.tolist(),
                "values": top.values.tolist(),
                "field": field
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def get_sales_by_region(df: pd.DataFrame, field: str = "Sales Amount") -> Dict:
        """Get sales aggregated by region"""
        region_col = DataAnalyzer.find_column(df, DataAnalyzer.REGION_COLS)
        sales_col = DataAnalyzer.find_column(df, DataAnalyzer.SALES_COLS)
        
        if not region_col or not sales_col:
            return {"error": "Missing region or sales column"}
        
        try:
            by_region = df.groupby(region_col)[sales_col].sum().sort_values(ascending=False)
            return {
                "regions": by_region.index.tolist(),
                "values": by_region.values.tolist(),
                "field": field
            }
        except Exception as e:
            return {"error": str(e)}
    
    @staticmethod
    def get_growth_metrics(df: pd.DataFrame) -> Dict:
        """Calculate period-over-period growth (MoM, YoY)"""
        date_col = DataAnalyzer.find_column(df, DataAnalyzer.DATE_COLS)
        sales_col = DataAnalyzer.find_column(df, DataAnalyzer.SALES_COLS)
        
        if not date_col or not sales_col:
            return {"error": "Missing date or sales column"}
        
        try:
            df_copy = df.copy()
            df_copy[date_col] = pd.to_datetime(df_copy[date_col], errors='coerce')
            df_copy = df_copy.dropna(subset=[date_col, sales_col])
            
            # Monthly totals
            monthly = df_copy.groupby(df_copy[date_col].dt.to_period('M'))[sales_col].sum()
            
            # Month-over-month growth
            mom_growth = monthly.pct_change() * 100
            
            # Year-over-year growth
            yearly = df_copy.groupby(df_copy[date_col].dt.to_period('Y'))[sales_col].sum()
            yoy_growth = yearly.pct_change() * 100
            
            return {
                "mom": {
                    "periods": [str(p) for p in mom_growth.index[1:]],
                    "values": mom_growth.values[1:].tolist()
                },
                "yoy": {
                    "periods": [str(p) for p in yoy_growth.index[1:]],
                    "values": yoy_growth.values[1:].tolist()
                }
            }
        except Exception as e:
            return {"error": str(e)}


def analyze_sales_data(df: pd.DataFrame) -> Dict[str, Any]:
    """Perform comprehensive sales data analysis"""
    analysis = {
        "timestamp": datetime.now().isoformat(),
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": list(df.columns)
    }
    
    # Detect column types
    from handlers.csv_handler import CSVHandler
    analysis["numeric_fields"] = CSVHandler.detect_numeric_columns(df)
    analysis["date_fields"] = CSVHandler.detect_date_columns(df)
    analysis["categorical_fields"] = CSVHandler.detect_categorical_columns(df)
    
    # Check for missing columns
    is_valid, missing, available = CSVHandler.validate_csv(df)
    analysis["missing_columns"] = missing
    analysis["available_columns"] = available
    
    # Perform analyses if minimal columns available
    if not missing:
        analysis["time_trend"] = DataAnalyzer.get_time_trend(df, "monthly")
        analysis["top_products"] = DataAnalyzer.get_top_products(df, 10)
        analysis["top_customers"] = DataAnalyzer.get_top_customers(df, 10)
        analysis["by_region"] = DataAnalyzer.get_sales_by_region(df)
        analysis["growth"] = DataAnalyzer.get_growth_metrics(df)
    
    return analysis
