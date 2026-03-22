import scrapy


class CarhomeSpider(scrapy.Spider):
    name = "carhome"
    allowed_domains = ["car.autohome.com.cn"]
    # 请求接口是html的末尾不能加/
    start_urls = ["https://car.autohome.com.cn/price/brand-15.html"]

    def parse(self, response):
        name_list = response.xpath('//div[@class="main-title"]/a/text()')
        price_list = response.xpath('//div[@class="main-lever"]//span/span/text()')
        print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
        print(price_list)
        # 此时是一个列表
        print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
        print(name_list)
        # 取列表中的元素,然后取内容
        for i in range(len(name_list)):
            print(name_list[i].extract()+" "+price_list[i].extract())
        # for item in content:
        #     print(item.extract())
        # # print(content[0].extract())



