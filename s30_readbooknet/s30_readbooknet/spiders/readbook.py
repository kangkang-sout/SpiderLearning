import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule

from s30_readbooknet.items import S30ReadbooknetItem


class ReadbookSpider(CrawlSpider):
    name = "readbook"
    allowed_domains = ["www.dushu.com"]
    # 开发是由于第一页常作为初始页面，url可能与其他页面不一样
    start_urls = ["https://www.dushu.com/book/1188_1.html"]

    rules = (Rule(LinkExtractor(allow=r"/book/1188_\d+\.html"), callback="parse_item", follow=True),)
    # True 会自动向后爬取
    # 注意路径

    def parse_item(self, response):

        print('`````````````````````````````````````````````````````````````````````````')
        # item = {}
        #item["domain_id"] = response.xpath('//input[@id="sid"]/@value').get()
        #item["name"] = response.xpath('//div[@id="name"]').get()
        #item["description"] = response.xpath('//div[@id="description"]').get()
        img_list = response.xpath('//div[@class="bookslist"]//img')
        for img in img_list:
            src= img.xpath('./@data-original').extract_first()
            name = img.xpath('./@alt').extract_first()
            book = S30ReadbooknetItem(src=src,name=name)
            yield book
