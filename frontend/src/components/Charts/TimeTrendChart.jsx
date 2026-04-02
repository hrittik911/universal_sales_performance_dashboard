import React from 'react'
import Plot from 'react-plotly.js'
import './TimeTrendChart.css'

function TimeTrendChart({ data }) {
  if (!data || data.error) {
    return <div className="chart-error">Unable to load time trend data</div>
  }

  const plotData = [
    {
      x: data.periods || [],
      y: data.values || [],
      type: 'scatter',
      mode: 'lines+markers',
      name: 'Sales',
      line: { color: '#667eea', width: 3 },
      marker: { size: 8, color: '#667eea' },
      fill: 'tozeroy',
      fillcolor: 'rgba(102, 126, 234, 0.2)',
    }
  ]

  const layout = {
    title: '📈 Sales Trend (Monthly)',
    xaxis: { title: 'Month' },
    yaxis: { title: 'Sales Amount ($)' },
    hovermode: 'x unified',
    margin: { t: 40, r: 20, l: 60, b: 40 },
    plot_bgcolor: '#f8f9ff',
    paper_bgcolor: 'white',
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

export default TimeTrendChart
