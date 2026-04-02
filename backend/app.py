from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd
import io
import json
from datetime import datetime
from handlers.csv_handler import process_csv_upload
from utils.data_analyzer import analyze_sales_data

app = FastAPI(title="Universal Sales Performance Dashboard API")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store uploaded data in memory (for single-user local app)
uploaded_data = {
    "df": None,
    "filename": None,
    "upload_time": None,
    "analysis": None
}


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "timestamp": datetime.now().isoformat()}


@app.post("/api/upload")
async def upload_csv(file: UploadFile = File(...)):
    """Upload and process CSV file"""
    try:
        # Validate file type
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="File must be a CSV")
        
        # Read file content
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Store the uploaded data
        uploaded_data["df"] = df
        uploaded_data["filename"] = file.filename
        uploaded_data["upload_time"] = datetime.now().isoformat()
        
        # Perform initial analysis
        analysis = analyze_sales_data(df)
        uploaded_data["analysis"] = analysis
        
        return {
            "status": "success",
            "filename": file.filename,
            "rows": len(df),
            "columns": list(df.columns),
            "analysis": analysis
        }
    
    except pd.errors.ParserError as e:
        raise HTTPException(status_code=400, detail=f"Invalid CSV format: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/data/summary")
def get_data_summary():
    """Get summary of uploaded data"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    df = uploaded_data["df"]
    return {
        "filename": uploaded_data["filename"],
        "row_count": len(df),
        "columns": list(df.columns),
        "upload_time": uploaded_data["upload_time"]
    }


@app.get("/api/analysis/time-trend")
def get_time_trend(period: str = "monthly"):
    """Get time trend analysis (monthly or quarterly)"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    if "time_trend" not in analysis:
        raise HTTPException(status_code=400, detail="Missing date column for time trend")
    
    return analysis["time_trend"]


@app.get("/api/analysis/top-products")
def get_top_products(field: str = "Sales Amount"):
    """Get top 10 products"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    if "top_products" not in analysis:
        raise HTTPException(status_code=400, detail="Missing product data")
    
    return analysis["top_products"]


@app.get("/api/analysis/top-customers")
def get_top_customers(field: str = "Sales Amount"):
    """Get top 10 customers"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    if "top_customers" not in analysis:
        raise HTTPException(status_code=400, detail="Missing customer data")
    
    return analysis["top_customers"]


@app.get("/api/analysis/by-region")
def get_region_analysis(field: str = "Sales Amount"):
    """Get sales by region"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    if "by_region" not in analysis:
        raise HTTPException(status_code=400, detail="Missing region data")
    
    return analysis["by_region"]


@app.get("/api/analysis/growth")
def get_growth_analysis():
    """Get period-over-period growth (MoM, YoY)"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    if "growth" not in analysis:
        raise HTTPException(status_code=400, detail="Cannot calculate growth")
    
    return analysis["growth"]


@app.get("/api/analysis/missing-columns")
def get_missing_columns():
    """Get list of missing required columns"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    return {
        "missing_columns": analysis.get("missing_columns", []),
        "available_columns": analysis.get("available_columns", [])
    }


@app.get("/api/data/available-fields")
def get_available_fields():
    """Get available numeric fields for field parameter"""
    if uploaded_data["df"] is None:
        raise HTTPException(status_code=400, detail="No data uploaded yet")
    
    analysis = uploaded_data["analysis"]
    return {
        "numeric_fields": analysis.get("numeric_fields", []),
        "date_fields": analysis.get("date_fields", []),
        "categorical_fields": analysis.get("categorical_fields", [])
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
