import { useApi } from '../hooks/useApi'
import { formatNumber } from '../utils/format'

export default function StatsOverview() {
  const { data, loading } = useApi('/api/stats')

  if (loading) return <div className="loading">加载中...</div>

  const cards = [
    { label: '文章总数', value: formatNumber(data?.total_articles ?? 0), color: '#3b82f6' },
    { label: '商品总数', value: formatNumber(data?.total_products ?? 0), color: '#10b981' },
    { label: '数据来源', value: String(Object.keys(data?.source_breakdown ?? {}).length), color: '#f59e0b' },
    { label: '运行任务', value: '0', color: '#ef4444' },
  ]

  return (
    <div className="stats-grid">
      {cards.map(c => (
        <div key={c.label} className="stat-card" style={{ borderTopColor: c.color }}>
          <div className="stat-value">{c.value}</div>
          <div className="stat-label">{c.label}</div>
        </div>
      ))}
    </div>
  )
}
