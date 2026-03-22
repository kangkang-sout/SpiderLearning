import scrapy


class MovienetSpider(scrapy.Spider):
    name = "movienet"
    allowed_domains = ["www.dytt.to"]
    start_urls = ["https://www.dytt.to/html/gndy/dyzz/index.html"]

    def parse(self, response):

        name = response.xpath()
        src = response.xpath()



        # pass
