import requests
import scrapy

from s27_dangdangwang.items import S27DangdangwangItem



# yield scrapy.Request
# scrapy的get请求

class DangdangwangSpider(scrapy.Spider):
    name = "dangdangwang"
    allowed_domains = ["e.dangdang.com"]
    start_urls = ["http://e.dangdang.com/list-QGDS-dd_sale-0-1.html"]

    def parse(self, response):
        name_list = response.xpath('//div[@id="book_list"]/a/span/img/@alt')
        src_list = response.xpath('//div[@id="book_list"]/a/span/img/@src')

        for i in range(len(name_list)):
            name = name_list[i].extract()
            src = src_list[i].extract()
            book = S27DangdangwangItem(name=name, src=src)
            yield book

