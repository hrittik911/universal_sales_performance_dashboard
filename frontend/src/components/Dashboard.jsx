import React, { useState, useEffect } from 'react'
import axios from 'axios'
import TimeTrendChart from './Charts/TimeTrendChart'
import TopProductsChart from './Charts/TopProductsChart'
import TopCustomersChart from './Charts/TopCustomersChart'
import RegionMapChart from './Charts/RegionMapChart'
import GrowthChart from './Charts/GrowthChart'
import FieldParameterSelector from './FieldParameterSelector'
import './Dashboard.css'

function Dashboard({ data, resetDashboard }) {
  const [selectedField, setSelectedField] = useState('Sales Amount')
  const [analyses, setAnalyses] = useState({})
  const [loading, setLoading] = useState(true)
  const [availableFields, setAvailableFields] = useState([])

  useEffect(() => {
    fetchAnalyses()
    fetchAvailableFields()
  }, [])

  const fetchAnalyses = async () => {
    try {
      const [timeTrend, topProducts, topCustomers, byRegion, growth] = await Promise.all([
        axios.get('/api/analysis/time-trend?period=monthly'),
        axios.get(`/api/analysis/top-products?field=${selectedField}`),
        axios.get(`/api/analysis/top-customers?field=${selectedField}`),
        axios.get(`/api/analysis/by-region?field=${selectedField}`),
        axios.get('/api/analysis/growth'),
      ])

      setAnalyses({
        timeTrend: timeTrend.data,
        topProducts: topProducts.data,
        topCustomers: topCustomers.data,
        byRegion: byRegion.data,
        growth: growth.data,
      })
    } catch (err) {
      console.error('Failed to fetch analyses:', err)
    } finally {
      setLoading(false)
    }
  }

  const fetchAvailableFields = async () => {
    try {
      const response = await axios.get('/api/data/available-fields')
      setAvailableFields(response.data.numeric_fields || ['Sales Amount'])
    } catch (err) {
      console.error('Failed to fetch fields:', err)
    }
  }

  const handleFieldChange = (field) => {
    setSelectedField(field)
    setLoading(true)
    Promise.all([
      axios.get(`/api/analysis/top-products?field=${field}`),
      axios.get(`/api/analysis/top-customers?field=${field}`),
      axios.get(`/api/analysis/by-region?field=${field}`),
    ]).then(([pRes, cRes, rRes]) => {
      setAnalyses(prev => ({
        ...prev,
        topProducts: pRes.data,
        topCustomers: cRes.data,
        byRegion: rRes.data,
      }))
      setLoading(false)
    }).catch(err => {
      console.error('Failed to update field:', err)
      setLoading(false)
    })
  }

  if (loading && !Object.keys(analyses).length) {
    return <div className="loading">Loading analyses...</div>
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <div>
          <h2>Sales Performance Analysis</h2>
          <p>File: <strong>{data.filename}</strong> ({data.rows} rows)</p>
        </div>
        <button onClick={resetDashboard} className="reset-btn">⬆️ Upload New File</button>
      </div>

      <FieldParameterSelector 
        fields={availableFields}
        selectedField={selectedField}
        onFieldChange={handleFieldChange}
      />

      <div className="dashboard-grid">
        <div className="chart-container full-width">
          <TimeTrendChart data={analyses.timeTrend} />
        </div>

        <div className="chart-container">
          <TopProductsChart data={analyses.topProducts} field={selectedField} />
        </div>

        <div className="chart-container">
          <TopCustomersChart data={analyses.topCustomers} field={selectedField} />
        </div>

        <div className="chart-container full-width">
          <RegionMapChart data={analyses.byRegion} field={selectedField} />
        </div>

        <div className="chart-container full-width">
          <GrowthChart data={analyses.growth} />
        </div>
      </div>
    </div>
  )
}

export default Dashboard
