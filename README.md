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

- **后端:** Python 3.11 (Conda), Scrapy, Redis, Flask, SQLAlchemy, PostgreSQL
- **前端:** React 18, ECharts, Vite
- **部署:** Docker, Docker Compose
- **测试:** pytest (51 个测试用例，全部通过)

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

# 3. 初始化数据库（需要设置 PYTHONPATH）
# Windows 下直接使用 conda 环境的 Python 可执行文件
D:/AppCode/Anaconda/ana3/envs/crawler/python.exe -c "from pipeline.storage import init_db; init_db()"

# 4. 填充测试数据
D:/AppCode/Anaconda/ana3/envs/crawler/python.exe scripts/seed_data.py 200

# 5. 启动后端 API（端口 5000）
D:/AppCode/Anaconda/ana3/envs/crawler/python.exe -m api.app

# 6. 启动前端（端口 3000）
cd dashboard && npm install && npx vite --host
```

启动成功后访问 **http://localhost:3000** 查看数据看板。

## 停止服务

```bash
# 1. 停止前端 Vite（Node 进程）
taskkill //F //IM node.exe

# 2. 停止后端 Flask（找到 Python 进程并终止）
# 先查找进程 PID
tasklist | findstr python.exe
# 再根据 PID 终止
taskkill //F //PID <PID>

# 3. 停止 Docker 容器（Redis + PostgreSQL）
docker stop crawler-redis crawler-postgres
```

下次启动时只需 `docker start crawler-redis crawler-postgres` 恢复数据库，无需重新创建。

## 项目结构

```
distributed-crawler-platform/
├── config/                  # 配置管理（环境变量驱动）
│   └── settings.py          # Redis / PostgreSQL / Flask / 爬虫配置
├── scheduler/               # 分布式调度
│   ├── redis_queue.py       # Redis 队列封装（push/pop/去重）
│   └── task_scheduler.py    # 任务调度器（按 Spider 分队列）
├── spiders/                 # Scrapy 爬虫
│   ├── base_spider.py       # 爬虫基类（UA 轮换、代理、重试、限速）
│   ├── news_spider.py       # 新闻资讯爬虫
│   └── product_spider.py    # 商品信息爬虫
├── pipeline/                # 数据处理管道
│   ├── cleaning.py          # 清洗管道（HTML 去除、截断、价格校验）
│   ├── dedup.py             # 去重管道（URL 归一化 + 内容哈希）
│   └── storage.py           # PostgreSQL 存储（SQLAlchemy ORM）
├── models/                  # 数据模型
│   ├── article.py           # 文章模型（dataclass）
│   └── product.py           # 商品模型（dataclass，含折扣计算）
├── api/                     # Flask REST API
│   ├── app.py               # 应用工厂 + 入口（自动注入 DB session）
│   └── routes/
│       ├── articles.py      # 文章列表（分页）
│       ├── products.py      # 商品列表（分页）
│       ├── stats.py         # 统计数据（总数 + 来源分布）
│       └── tasks.py         # 爬虫任务管理（创建/列表）
├── dashboard/               # React 数据看板
│   ├── src/
│   │   ├── main.jsx         # 入口文件（React 挂载点）
│   │   ├── App.jsx          # 主布局
│   │   ├── App.css          # 全局样式
│   │   ├── components/
│   │   │   ├── StatsOverview.jsx  # 统计概览卡片
│   │   │   ├── TrendChart.jsx     # 趋势折线图（ECharts）
│   │   │   ├── SourcePie.jsx      # 来源分布饼图（ECharts）
│   │   │   ├── DataTable.jsx      # 文章列表表格（分页）
│   │   │   └── TaskMonitor.jsx    # 任务监控面板
│   │   ├── hooks/
│   │   │   └── useApi.js          # 数据请求 Hook
│   │   └── utils/
│   │       └── format.js          # 数据格式化工具
│   ├── vite.config.js       # Vite 配置（代理 /api → Flask）
│   └── Dockerfile            # 多阶段构建（build + nginx）
├── scripts/
│   ├── run_crawler.py        # 爬虫启动脚本（CLI 参数）
│   └── seed_data.py          # 测试数据填充（Faker）
├── tests/                    # pytest 测试
│   ├── conftest.py           # Flask 测试 fixtures
│   ├── test_storage.py       # 数据模型 + PostgreSQL 存储测试
│   ├── test_redis_queue.py   # Redis 队列测试
│   ├── test_task_scheduler.py # 任务调度器测试
│   ├── test_base_spider.py   # 爬虫基类测试
│   ├── test_cleaning.py      # 清洗管道测试
│   ├── test_dedup.py         # 去重管道测试
│   ├── test_api_articles.py  # 文章 API 测试
│   ├── test_api_stats.py     # 统计 API 测试
│   ├── test_api_tasks.py     # 任务 API 测试
│   └── test_integration.py   # 端到端集成测试
├── docker-compose.yml        # 服务编排（Redis + PostgreSQL + API + Dashboard）
├── Dockerfile                # Python 后端镜像
├── requirements.txt          # Python 依赖
└── .env.example             # 环境变量模板
```

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/articles?page=1&per_page=20` | 文章列表（分页） |
| GET | `/api/products?page=1&per_page=20` | 商品列表（分页） |
| GET | `/api/stats` | 统计数据（总数 + 来源分布） |
| POST | `/api/tasks` | 创建爬虫任务（`{spider, seed_urls}`） |
| GET | `/api/tasks` | 查看任务列表 |

## 运行测试

```bash
# 确保 crawler conda 环境已激活，Redis 和 PostgreSQL 已启动
PYTHONIOENCODING=utf-8 pytest tests/ -v
```

## 开发注意事项

- Windows 环境下 `conda run` 存在 GBK 编码问题，建议直接调用 `D:/AppCode/Anaconda/ana3/envs/crawler/python.exe`
- Flask 3.x 移除了 `request.app`，路由中使用 `current_app` 代替
- Vite 需要通过 `main.jsx` 作为入口文件挂载 React，不能直接在 `index.html` 中引入 `App.jsx`
- 运行测试前需设置 `PYTHONIOENCODING=utf-8` 避免 Windows 控制台编码错误
- `api/app.py` 的 `create_app()` 会自动注入 PostgreSQL session 到 `current_app.extensions["db"]`（测试模式下跳过）

## 可扩展方向

- IP 代理池集成
- Kafka 消息队列替代 Redis（大规模场景）
- Kubernetes 部署
- 时序数据存储（InfluxDB）
- 爬虫监控告警（Prometheus + Grafana）
