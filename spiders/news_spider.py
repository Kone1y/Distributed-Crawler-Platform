import scrapy
from spiders.base_spider import BaseSpider


class NewsSpider(BaseSpider):
    name = "news"
    start_urls = []

    def parse(self, response):
        articles = response.css("article, .article, .post, .news-item")
        for article in articles:
            title_el = article.css("h1 a, h2 a, h3 a, .title a")
            href = title_el.attrib.get("href", "")
            if not href:
                continue

            item = {
                "title": "".join(article.css("h1::text, h2::text, h3::text, .title::text").getall()).strip(),
                "url": response.urljoin(href),
                "source": self.parse_domain(response.url),
                "author": "".join(article.css(".author::text, .byline::text").getall()).strip(),
                "publish_time": article.css("time::attr(datetime), .date::text").get("").strip(),
                "content": "",
            }

            if item["url"]:
                yield scrapy.Request(
                    url=item["url"],
                    headers=self.build_headers(),
                    callback=self.parse_article,
                    meta={"item": item},
                )

        next_page = response.css('a.next::attr(href), a:contains("下一页")::attr(href)').get()
        if next_page:
            yield response.follow(next_page, headers=self.build_headers(), callback=self.parse)

    def parse_article(self, response):
        item = response.meta["item"]
        content_parts = response.css("p::text, .content::text, article p::text").getall()
        item["content"] = "\n".join(p.strip() for p in content_parts if p.strip())
        if item["content"]:
            yield item
