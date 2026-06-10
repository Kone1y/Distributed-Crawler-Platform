"""启动分布式爬虫的入口脚本"""
import argparse
import sys
import redis
from scrapy.crawler import CrawlerProcess

from scheduler.task_scheduler import TaskScheduler
from config.settings import REDIS_CONFIG


def main():
    parser = argparse.ArgumentParser(description="分布式爬虫启动器")
    parser.add_argument("--spider", required=True, choices=["news", "product"], help="爬虫类型")
    parser.add_argument("--seeds", nargs="+", required=True, help="种子 URL 列表")
    parser.add_argument("--max-pages", type=int, default=100, help="最大采集页数")
    args = parser.parse_args()

    r = redis.Redis(**REDIS_CONFIG, decode_responses=True)
    scheduler = TaskScheduler(r)

    tasks = [{"url": url, "spider": args.spider} for url in args.seeds]
    enqueued = scheduler.enqueue(tasks)
    print(f"[Scheduler] 入队 {enqueued} 个初始任务")

    process = CrawlerProcess(settings={
        "CONCURRENT_REQUESTS": 16,
        "DOWNLOAD_DELAY": 1.0,
        "LOG_LEVEL": "INFO",
    })

    if args.spider == "news":
        from spiders.news_spider import NewsSpider
        spider_cls = NewsSpider
    else:
        from spiders.product_spider import ProductSpider
        spider_cls = ProductSpider

    spider_cls.start_urls = args.seeds
    process.crawl(spider_cls)
    process.start()


if __name__ == "__main__":
    main()
