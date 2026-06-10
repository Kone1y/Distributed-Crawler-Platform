import { useState } from 'react'
import StatsOverview from './components/StatsOverview'
import TrendChart from './components/TrendChart'
import SourcePie from './components/SourcePie'
import DataTable from './components/DataTable'
import TaskMonitor from './components/TaskMonitor'

export default function App() {
  const [page, setPage] = useState(1)

  return (
    <div className="app">
      <header className="app-header">
        <h1>爬虫数据分析平台</h1>
      </header>
      <main className="app-main">
        <section className="section">
          <StatsOverview />
        </section>
        <section className="section charts-row">
          <div className="chart-card">
            <TrendChart />
          </div>
          <div className="chart-card">
            <SourcePie />
          </div>
        </section>
        <section className="section table-section">
          <div className="card">
            <DataTable page={page} onPageChange={setPage} />
          </div>
          <div className="card">
            <TaskMonitor />
          </div>
        </section>
      </main>
      <style>{`
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, 'Segoe UI', sans-serif; background: #f0f2f5; color: #333; }
        .app-header { background: #1a1a2e; color: white; padding: 20px 32px; }
        .app-header h1 { font-size: 22px; font-weight: 600; }
        .app-main { max-width: 1400px; margin: 0 auto; padding: 24px; }
        .section { margin-bottom: 24px; }
        .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
        .stat-card { background: white; border-radius: 8px; padding: 24px; border-top: 4px solid; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        .stat-value { font-size: 32px; font-weight: 700; }
        .stat-label { font-size: 14px; color: #666; margin-top: 8px; }
        .charts-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
        .chart-card, .card { background: white; border-radius: 8px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        .table-section { display: grid; grid-template-columns: 2fr 1fr; gap: 16px; }
        .data-table-wrapper h3, .task-monitor h3 { margin-bottom: 12px; font-size: 16px; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 10px 12px; text-align: left; border-bottom: 1px solid #eee; }
        th { background: #fafafa; font-weight: 600; font-size: 13px; }
        td a { color: #3b82f6; text-decoration: none; }
        td a:hover { text-decoration: underline; }
        .badge { display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
        .badge-clean { background: #d1fae5; color: #065f46; }
        .badge-pending { background: #fef3c7; color: #92400e; }
        .badge-invalid { background: #fee2e2; color: #991b1b; }
        .pagination { display: flex; align-items: center; justify-content: center; gap: 12px; margin-top: 16px; }
        .pagination button { padding: 6px 16px; border: 1px solid #d1d5db; border-radius: 4px; background: white; cursor: pointer; }
        .pagination button:disabled { opacity: 0.5; cursor: not-allowed; }
        .task-monitor ul { list-style: none; }
        .task-monitor li { display: flex; align-items: center; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #f0f0f0; }
        .task-status { padding: 2px 8px; border-radius: 4px; font-size: 12px; background: #dbeafe; color: #1e40af; }
        .task-name { font-weight: 500; }
        .task-urls { color: #666; font-size: 13px; }
        .loading { text-align: center; padding: 40px; color: #999; }
        .empty { text-align: center; padding: 20px; color: #999; }
      `}</style>
    </div>
  )
}
