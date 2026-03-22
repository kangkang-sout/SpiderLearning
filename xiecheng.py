import scrapy


class XiechengSpider(scrapy.Spider):
    name = "xiecheng"
    allowed_domains = ["you.ctrip.com"]
    start_urls = ["https://you.ctrip.com/sight/nanyang591/61343.html#comment"]

    def parse(self, response):
        pass
