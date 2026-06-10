import { useApi } from '../hooks/useApi'

export default function TaskMonitor() {
  const { data, loading } = useApi('/api/tasks')

  if (loading) return <div className="loading">加载中...</div>
  const tasks = data?.tasks ?? []

  return (
    <div className="task-monitor">
      <h3>任务监控</h3>
      {tasks.length === 0 ? (
        <p className="empty">暂无运行任务</p>
      ) : (
        <ul>
          {tasks.map(t => (
            <li key={t.id}>
              <span className="task-name">{t.spider}</span>
              <span className={`task-status ${t.status}`}>{t.status}</span>
              <span className="task-urls">{t.seed_urls?.length ?? 0} URLs</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
