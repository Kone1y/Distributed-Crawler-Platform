import scrapy
from spiders.base_spider import BaseSpider


class ProductSpider(BaseSpider):
    name = "product"
    start_urls = []

    def parse(self, response):
        products = response.css(".product, .item, .goods, .card")
        for product in products:
            link = product.css("a::attr(href)").get("")
            if not link:
                continue

            item = {
                "name": "".join(product.css(".name::text, .title::text, h3::text").getall()).strip(),
                "url": response.urljoin(link),
                "source": self.parse_domain(response.url),
                "price_text": product.css(".price::text, .price span::text").get("").strip(),
                "image_url": product.css("img::attr(src)").get(""),
                "category": "".join(product.css(".category::text, .tag::text").getall()).strip(),
            }

            yield scrapy.Request(
                url=item["url"],
                headers=self.build_headers(),
                callback=self.parse_product,
                meta={"item": item},
            )

        next_page = response.css('a.next::attr(href), a:contains("下一页")::attr(href)').get()
        if next_page:
            yield response.follow(next_page, headers=self.build_headers(), callback=self.parse)

    def parse_product(self, response):
        item = response.meta["item"]
        price_text = response.css(".price::text, #price::text").get("").strip().replace(",", "")
        try:
            item["price"] = float(price_text)
        except ValueError:
            item["price"] = 0.0

        original_price_text = response.css(
            ".original-price::text, .old-price::text, del::text"
        ).get("").strip().replace(",", "")
        try:
            item["original_price"] = float(original_price_text)
        except ValueError:
            item["original_price"] = None

        item.pop("price_text", None)
        yield item
