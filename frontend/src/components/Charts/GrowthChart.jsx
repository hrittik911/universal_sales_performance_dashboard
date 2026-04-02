import React from 'react'
import Plot from 'react-plotly.js'
import './GrowthChart.css'

function GrowthChart({ data }) {
  if (!data || data.error) {
    return <div className="chart-error">Unable to calculate growth metrics</div>
  }

  const plotData = [
    {
      x: data.mom?.periods || [],
      y: data.mom?.values || [],
      type: 'bar',
      name: 'Month-over-Month (%)',
      marker: { color: '#4CAF50' },
    },
    {
      x: data.yoy?.periods || [],
      y: data.yoy?.values || [],
      type: 'bar',
      name: 'Year-over-Year (%)',
      marker: { color: '#FF9800' },
    }
  ]

  const layout = {
    title: '📊 Period-over-Period Growth',
    xaxis: { title: 'Period' },
    yaxis: { title: 'Growth Rate (%)' },
    barmode: 'group',
    margin: { t: 40, r: 20, l: 60, b: 40 },
    plot_bgcolor: '#f8f9ff',
    paper_bgcolor: 'white',
    hovermode: 'x unified',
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

export default GrowthChart
