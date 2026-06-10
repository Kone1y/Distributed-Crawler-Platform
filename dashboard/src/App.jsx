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
    </div>
  )
}
