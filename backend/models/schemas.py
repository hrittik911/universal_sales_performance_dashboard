from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class CSVUploadResponse(BaseModel):
    status: str
    filename: str
    rows: int
    columns: List[str]
    analysis: Dict[str, Any]


class DataSummary(BaseModel):
    filename: str
    row_count: int
    columns: List[str]
    upload_time: str


class TimeTrendData(BaseModel):
    periods: List[str]
    values: List[float]
    period_type: str


class TopProductsData(BaseModel):
    products: List[str]
    values: List[float]
    field: str


class TopCustomersData(BaseModel):
    customers: List[str]
    values: List[float]
    field: str


class RegionAnalysisData(BaseModel):
    regions: List[str]
    values: List[float]
    field: str


class GrowthMetrics(BaseModel):
    mom: Dict[str, Any]
    yoy: Dict[str, Any]


class MissingColumnsResponse(BaseModel):
    missing_columns: List[str]
    available_columns: List[str]


class AvailableFieldsResponse(BaseModel):
    numeric_fields: List[str]
    date_fields: List[str]
    categorical_fields: List[str]
