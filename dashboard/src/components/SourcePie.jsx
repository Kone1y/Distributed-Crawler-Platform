import ReactECharts from 'echarts-for-react'
import { useApi } from '../hooks/useApi'

export default function SourcePie() {
  const { data, loading } = useApi('/api/stats')

  if (loading) return <div className="loading">加载中...</div>

  const breakdown = data?.source_breakdown ?? {}
  const option = {
    title: { text: '数据来源分布', left: 'center' },
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      data: Object.entries(breakdown).map(([name, value]) => ({ name, value })),
      label: { formatter: '{b}\n{d}%' },
    }],
  }

  return <ReactECharts option={option} style={{ height: 350 }} />
}
