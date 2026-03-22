import scrapy


class WubatongchengSpider(scrapy.Spider):
    name = "wubatongcheng"
    allowed_domains = ["cn.58.com"]
    start_urls = ["https://cn.58.com/sou/?key=%E5%89%8D%E7%AB%AF%E5%BC%80%E5%8F%91&classpolicy=classify_E%2Cuuid_55dC7QKiXJsz68eJcprK645T2Qh3xMs6&search_uuid=55dC7QKiXJsz68eJcprK645T2Qh3xMs6&search_type=input"]

    def parse(self, response):
        # 返回网页源码
        content = response.text
        # 返回网页源码的二进制数据
        # response.body
        # response.xpath()
        # response.extract()   提取seletor对象的data属性值    string
        # response.extract_first()   提取seletor列表的第一个数据
        # print("------------------------------------------------------")
        print(content)
