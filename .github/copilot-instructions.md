# Universal Sales Performance Dashboard - Copilot Instructions

This workspace contains a full-stack sales analytics application built with FastAPI (backend) and React (frontend).

## Quick Start

### Backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
API runs on: http://localhost:8000

### Frontend:
```bash
cd frontend
npm install
npm run dev
```
App runs on: http://localhost:3000

## Project Overview

- **Backend**: FastAPI server handling CSV uploads and data analysis
- **Frontend**: React dashboard with interactive Plotly visualizations
- **Data Processing**: Pandas-based sales analytics engine

## Key Features

1. CSV upload with validation
2. Time series analysis (monthly/quarterly)
3. Top 10 products & customers analysis
4. Regional sales breakdown
5. Period-over-period growth calculations
6. Field parameter switching
7. Automatic date detection
8. Missing data handling

## File Structure

- `backend/app.py` - FastAPI application
- `backend/handlers/csv_handler.py` - CSV processing
- `backend/utils/data_analyzer.py` - Analytics engine
- `frontend/src/App.jsx` - React main component
- `frontend/src/components/` - React components
