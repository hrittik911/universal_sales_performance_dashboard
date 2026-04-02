import React from 'react'
import Plot from 'react-plotly.js'
import './RegionMapChart.css'

function RegionMapChart({ data, field }) {
  if (!data || data.error) {
    return <div className="chart-error">Unable to load region data</div>
  }

  const plotData = [
    {
      x: data.regions || [],
      y: data.values || [],
      type: 'bar',
      marker: { 
        color: data.values || [],
        colorscale: 'Viridis',
        showscale: true,
      },
      name: field,
    }
  ]

  const layout = {
    title: `🗺️ Sales by Region (${field})`,
    xaxis: { title: 'Region' },
    yaxis: { title: field },
    margin: { t: 40, r: 20, l: 60, b: 40 },
    plot_bgcolor: '#f8f9ff',
    paper_bgcolor: 'white',
    height: 400,
    coloraxis: {
      colorscale: 'Viridis'
    }
  }

  return (
    <div className="chart">
      <Plot
        data={plotData}
        layout={layout}
        responsive
        config={{ responsive: true, displayModeBar: false }}
      />
    </div>
  )
}

export default RegionMapChart
