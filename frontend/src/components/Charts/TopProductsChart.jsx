import React from 'react'
import Plot from 'react-plotly.js'
import './TopProductsChart.css'

function TopProductsChart({ data, field }) {
  if (!data || data.error) {
    return <div className="chart-error">Unable to load products data</div>
  }

  const plotData = [
    {
      x: data.values || [],
      y: data.products || [],
      type: 'bar',
      orientation: 'h',
      marker: { color: '#764ba2' },
      name: field,
    }
  ]

  const layout = {
    title: `🏆 Top 10 Products (by ${field})`,
    xaxis: { title: field },
    yaxis: { title: 'Product' },
    margin: { t: 40, r: 20, l: 150, b: 40 },
    plot_bgcolor: '#f8f9ff',
    paper_bgcolor: 'white',
    height: 400,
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

export default TopProductsChart
