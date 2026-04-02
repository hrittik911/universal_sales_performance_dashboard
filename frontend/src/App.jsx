import React, { useState } from 'react'
import './App.css'
import UploadForm from './components/UploadForm'
import Dashboard from './components/Dashboard'
import MissingDataCard from './components/MissingDataCard'

function App() {
  const [uploadedData, setUploadedData] = useState(null)
  const [missingColumns, setMissingColumns] = useState([])
  const [loading, setLoading] = useState(false)

  const handleUploadSuccess = (data) => {
    setUploadedData(data)
    if (data.analysis && data.analysis.missing_columns) {
      setMissingColumns(data.analysis.missing_columns)
    } else {
      setMissingColumns([])
    }
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>📊 Universal Sales Performance Dashboard</h1>
        <p>Upload your sales CSV and get instant insights</p>
      </header>

      <main className="app-main">
        {!uploadedData ? (
          <UploadForm onUploadSuccess={handleUploadSuccess} setLoading={setLoading} />
        ) : (
          <>
            {missingColumns.length > 0 && (
              <MissingDataCard missingColumns={missingColumns} />
            )}
            <Dashboard data={uploadedData} resetDashboard={() => setUploadedData(null)} />
          </>
        )}
      </main>

      <footer className="app-footer">
        <p>© 2026 Universal Sales Performance Dashboard. All rights reserved.</p>
      </footer>
    </div>
  )
}

export default App
