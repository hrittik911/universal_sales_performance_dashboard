import React from 'react'
import './FieldParameterSelector.css'

function FieldParameterSelector({ fields, selectedField, onFieldChange }) {
  return (
    <div className="field-selector">
      <label htmlFor="field-select">🎯 Analyze By:</label>
      <select 
        id="field-select"
        value={selectedField}
        onChange={(e) => onFieldChange(e.target.value)}
        className="field-select"
      >
        {fields.map(field => (
          <option key={field} value={field}>
            {field}
          </option>
        ))}
      </select>
      <p className="field-hint">Switch between different metrics to analyze</p>
    </div>
  )
}

export default FieldParameterSelector
