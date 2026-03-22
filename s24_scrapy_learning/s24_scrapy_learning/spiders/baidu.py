import scrapy


class BaiduSpider(scrapy.Spider):
    # 爬虫的名字
    name = "baidu"
    # 允许访问的域名
    allowed_domains = ["www.baidu.com"]
    # 初始的url地址
    start_urls = ["http://www.baidu.com"]

    def parse(self, response):
        print("一个小人")
