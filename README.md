# 分布式爬虫 + 数据分析平台

基于 Scrapy + Redis + Flask + React 构建的分布式爬虫系统，支持多数据源采集、自动清洗、数据存储与实时可视化看板。

## 架构

```
采集层 (Scrapy Spiders)  →  调度层 (Redis Queue)
         ↓                         ↓
    爬虫基类               TaskScheduler
  (反爬/重试/限速)          (按 Spider 分队列)
         ↓                         ↓
    清洗管道  →  去重管道  →  PostgreSQL 存储
         ↓
    Flask REST API  →  React + ECharts 数据看板
```

## 技术栈

- **后端:** Python 3.11, Scrapy, Redis, Flask, SQLAlchemy, PostgreSQL
- **前端:** React 18, ECharts, Vite
- **部署:** Docker, Docker Compose
- **测试:** pytest (51 个测试用例)

## 快速启动

### 方式一: Docker Compose（推荐）

```bash
docker-compose up --build -d
# 填充测试数据
docker-compose exec api python scripts/seed_data.py 200
# 访问看板
open http://localhost:3000
```

### 方式二: 本地开发

```bash
# 1. 创建 conda 环境
conda create -n crawler python=3.11
conda activate crawler
pip install -r requirements.txt

# 2. 启动 Redis 和 PostgreSQL（Docker）
docker run -d --name crawler-redis -p 6379:6379 redis:7-alpine
docker run -d --name crawler-postgres \
  -e POSTGRES_USER=crawler -e POSTGRES_PASSWORD=crawler_dev_2024 -e POSTGRES_DB=crawler_db \
  -p 5432:5432 postgres:16-alpine

# 3. 初始化数据库
python -c "from pipeline.storage import init_db; init_db()"

# 4. 填充测试数据
python scripts/seed_data.py 200

# 5. 启动后端 API
python -m api.app

# 6. 启动前端
cd dashboard && npm install && npm run dev
```

## 项目结构

```
distributed-crawler-platform/
├── config/              # 配置管理
├── scheduler/           # Redis 队列 + 任务调度
├── spiders/             # Scrapy 爬虫
├── pipeline/            # 清洗 / 去重 / 存储
├── models/              # 数据模型
├── api/                 # Flask REST API
├── dashboard/           # React 数据看板
├── scripts/             # 启动脚本 / 数据填充
└── tests/               # pytest 测试
```

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/articles?page=1&per_page=20` | 文章列表（分页） |
| GET | `/api/products?page=1&per_page=20` | 商品列表（分页） |
| GET | `/api/stats` | 统计数据 |
| POST | `/api/tasks` | 创建爬虫任务 |
| GET | `/api/tasks` | 查看任务列表 |

## 运行测试

```bash
conda activate crawler
PYTHONIOENCODING=utf-8 pytest tests/ -v
```

## 可扩展方向

- IP 代理池集成
- Kafka 消息队列替代 Redis（大规模场景）
- Kubernetes 部署
- 时序数据存储（InfluxDB）
- 爬虫监控告警（Prometheus + Grafana）
