import { useApi } from '../hooks/useApi'
import { formatDate } from '../utils/format'

export default function DataTable({ page, onPageChange }) {
  const { data, loading } = useApi(`/api/articles?page=${page}&per_page=10`)

  if (loading) return <div className="loading">加载中...</div>
  const articles = data?.articles ?? []
  const total = data?.total ?? 0
  const totalPages = Math.ceil(total / 10)

  return (
    <div className="data-table-wrapper">
      <h3>文章列表</h3>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>标题</th>
            <th>来源</th>
            <th>作者</th>
            <th>采集时间</th>
            <th>状态</th>
          </tr>
        </thead>
        <tbody>
          {articles.map(a => (
            <tr key={a.id}>
              <td>{a.id}</td>
              <td><a href={a.url} target="_blank" rel="noreferrer">{a.title}</a></td>
              <td>{a.source}</td>
              <td>{a.author || '-'}</td>
              <td>{formatDate(a.crawled_at)}</td>
              <td><span className={`badge badge-${a.status}`}>{a.status}</span></td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className="pagination">
        <button disabled={page <= 1} onClick={() => onPageChange(page - 1)}>上一页</button>
        <span>{page} / {totalPages || 1}</span>
        <button disabled={page >= totalPages} onClick={() => onPageChange(page + 1)}>下一页</button>
      </div>
    </div>
  )
}
