import React from 'react'
import './MissingDataCard.css'

function MissingDataCard({ missingColumns }) {
  return (
    <div className="missing-data-card">
      <div className="missing-data-content">
        <h3>⚠️ Missing Optional Columns</h3>
        <p>The following columns are missing from your CSV:</p>
        <ul className="missing-list">
          {missingColumns.map((col, idx) => (
            <li key={idx}>{col}</li>
          ))}
        </ul>
        <p className="missing-note">
          Some analysis features may be limited. The dashboard will show data for available columns only.
        </p>
      </div>
    </div>
  )
}

export default MissingDataCard
