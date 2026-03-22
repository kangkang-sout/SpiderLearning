import scrapy


class DangdangwangSpider(scrapy.Spider):
    name = "dangdangwang"
    allowed_domains = ["e.dangdang.com"]
    start_urls = ["http://e.dangdang.com/list-QGDS-dd_sale-0-1.html"]

    def parse(self, response):
        pass
