import ReactECharts from 'echarts-for-react'

export default function TrendChart() {
  const days = Array.from({ length: 7 }, (_, i) => {
    const d = new Date()
    d.setDate(d.getDate() - 6 + i)
    return `${d.getMonth() + 1}/${d.getDate()}`
  })

  const option = {
    title: { text: '采集趋势（近7天）', left: 'center' },
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: days },
    yAxis: { type: 'value', name: '采集量' },
    series: [
      { name: '文章', type: 'line', smooth: true, data: [120, 200, 150, 310, 250, 420, 380] },
      { name: '商品', type: 'line', smooth: true, data: [80, 130, 95, 200, 180, 280, 240] },
    ],
    legend: { bottom: 0 },
  }

  return <ReactECharts option={option} style={{ height: 350 }} />
}
