# Universal Sales Performance Dashboard

A modern, full-stack web application for uploading and analyzing sales data with interactive visualizations and key performance insights.

## Features

✨ **Core Capabilities:**
- **CSV Upload** - Drag-and-drop support for sales data files
- **Time Series Analysis** - Monthly and quarterly sales trends
- **Top Products & Customers** - Identify best-performing products and customers
- **Regional Analysis** - Sales performance by region with visual breakdown
- **Growth Metrics** - Month-over-month (MoM) and year-over-year (YoY) growth calculations
- **Field Parameter** - Switch between Sales Amount, Quantity, Profit, and other numeric metrics
- **Automatic Date Detection** - Smart date hierarchy recognition
- **Missing Data Handling** - Graceful display of errors when required columns are missing

## Tech Stack

**Backend:**
- FastAPI (Python web framework)
- Pandas (data manipulation & analysis)
- NumPy (numerical computing)

**Frontend:**
- React 18 (UI framework)
- Vite (build tool)
- Plotly.js (interactive visualizations)
- Axios (HTTP client)

## Project Structure

```
universal_sales_performance_dashboard/
├── backend/
│   ├── app.py                 # Main FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── handlers/
│   │   └── csv_handler.py     # CSV processing & validation
│   ├── utils/
│   │   ├── data_analyzer.py   # Sales analysis logic
│   │   └── validators.py      # Data validation utilities
│   └── models/
│       └── schemas.py         # Pydantic data models
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── public/
    │   └── index.html
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── index.css
        ├── App.css
        └── components/
            ├── UploadForm.jsx
            ├── Dashboard.jsx
            ├── FieldParameterSelector.jsx
            ├── MissingDataCard.jsx
            └── Charts/
                ├── TimeTrendChart.jsx
                ├── TopProductsChart.jsx
                ├── TopCustomersChart.jsx
                ├── RegionMapChart.jsx
                └── GrowthChart.jsx
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip package manager
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the FastAPI server:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

**API Documentation:** 
- Interactive API docs: http://localhost:8000/docs
- ReDoc documentation: http://localhost:8000/redoc

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Usage

1. **Upload CSV**: Navigate to the dashboard and upload a CSV file
2. **Select Analysis Metric**: Use the field parameter to switch between different metrics (Sales Amount, Quantity, Profit, etc.)
3. **View Insights**: Explore the five main analyses:
   - Sales Trend: Monthly sales pattern
   - Top 10 Products: Best-selling products
   - Top 10 Customers: Highest-value customers
   - Sales by Region: Geographic performance breakdown
   - Growth Metrics: MoM and YoY percentage changes

## CSV Format Requirements

Your CSV file should include the following columns (case-insensitive):

```
Order Date,Sales Amount,Product Category,Customer Name,Region
2024-01-15,1500.00,Electronics,John Doe,North
2024-01-16,2300.50,Furniture,Jane Smith,East
2024-01-17,890.00,Electronics,Bob Johnson,West
```

**Required Columns:**
- Order Date
- Sales Amount
- Product Category
- Customer Name
- Region

**Optional Columns:**
- Quantity
- Profit

## API Endpoints

### Upload & Summary
- `POST /api/upload` - Upload CSV file
- `GET /api/data/summary` - Get upload summary
- `GET /api/data/available-fields` - Get available numeric fields for analysis

### Analysis Endpoints
- `GET /api/analysis/time-trend?period=monthly` - Time trend analysis
- `GET /api/analysis/top-products?field=Sales Amount` - Top products
- `GET /api/analysis/top-customers?field=Sales Amount` - Top customers
- `GET /api/analysis/by-region?field=Sales Amount` - Sales by region
- `GET /api/analysis/growth` - Growth metrics (MoM, YoY)
- `GET /api/analysis/missing-columns` - List missing columns

## Error Handling

- **Missing Required Columns**: Shows a warning card with missing fields
- **Invalid CSV Format**: Returns error with parsing details
- **No Data**: Displays friendly error messages for empty analysis results
- **Type Errors**: Validates column types and suggests alternatives

## Development

### Running Both Servers Locally

Terminal 1 (Backend):
```bash
cd backend
python app.py
```

Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

### Production Build

Frontend:
```bash
cd frontend
npm run build
```

This creates optimized files in the `dist/` directory.

## Performance Notes

- Data is stored in-memory (suitable for local development)
- For production with multiple users, implement database storage
- Large CSV files (>100MB) may require optimization
- Date parsing is flexible but performs best with standard formats (YYYY-MM-DD, MM/DD/YYYY)

## Future Enhancements

- [ ] Database persistence (PostgreSQL/MongoDB)
- [ ] User authentication & multi-user support
- [ ] Advanced map visualization with Leaflet
- [ ] Drill-down analytics
- [ ] Custom report generation (PDF export)
- [ ] Real-time data streaming
- [ ] Machine learning forecasting

## License

MIT

## Support

For issues, questions, or feature requests, please create an issue in the repository.

---

**Built for modern sales analytics workflows** 📊
