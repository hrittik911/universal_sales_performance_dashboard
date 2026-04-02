import React, { useState } from 'react'
import axios from 'axios'
import './UploadForm.css'

function UploadForm({ onUploadSuccess, setLoading }) {
  const [file, setFile] = useState(null)
  const [error, setError] = useState('')
  const [uploading, setUploading] = useState(false)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      if (!selectedFile.name.endsWith('.csv')) {
        setError('Please select a CSV file')
        setFile(null)
        return
      }
      setFile(selectedFile)
      setError('')
    }
  }

  const handleUpload = async (e) => {
    e.preventDefault()
    if (!file) {
      setError('Please select a file')
      return
    }

    setUploading(true)
    setLoading(true)
    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await axios.post('/api/upload', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      })
      onUploadSuccess(response.data)
      setFile(null)
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to upload file')
    } finally {
      setUploading(false)
      setLoading(false)
    }
  }

  return (
    <div className="upload-container">
      <div className="upload-card">
        <h2>Upload Sales Data</h2>
        <p className="upload-subtitle">Select a CSV file with your sales data</p>
        
        <form onSubmit={handleUpload} className="upload-form">
          <div className="form-group">
            <label htmlFor="file-input" className="file-input-label">
              <input
                type="file"
                id="file-input"
                accept=".csv"
                onChange={handleFileChange}
                disabled={uploading}
                className="file-input"
              />
              <span className="file-input-text">
                {file ? `📁 ${file.name}` : '📤 Click to upload or drag & drop'}
              </span>
            </label>
            <p className="file-requirements">
              CSV format with columns like: Order Date, Sales Amount, Product Category, Customer Name, Region
            </p>
          </div>

          {error && <div className="error-message">{error}</div>}

          <button 
            type="submit" 
            className="upload-btn"
            disabled={!file || uploading}
          >
            {uploading ? 'Uploading...' : 'Upload & Analyze'}
          </button>
        </form>

        <div className="example-csv">
          <h3>Example CSV Structure:</h3>
          <pre>Order Date,Sales Amount,Product Category,Customer Name,Region
2024-01-15,1500.00,Electronics,John Doe,North
2024-01-16,2300.50,Furniture,Jane Smith,East
2024-01-17,890.00,Electronics,Bob Johnson,West</pre>
        </div>
      </div>
    </div>
  )
}

export default UploadForm
