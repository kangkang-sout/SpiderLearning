import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule

from s31_xiechengtravel.items import S31XiechengtravelItem


class XiechengSpider(scrapy.Spider):
    name = "xiecheng"
    allowed_domains = ["you.ctrip.com"]
    start_urls = ["https://you.ctrip.com/sight/nanyang591/61343.html"]

    def parse(self, response):
        for i in range(5):
            comment = response.xpath("//div[@id='commentModule']/div[@class='commentList']/div[@class='commentItem'][%s]//div[@class='commentDetail']/text()"%(i+1)).extract_first()
            print(comment)
            comment =S31XiechengtravelItem(comment=comment)
            yield comment
            # print(comment)





