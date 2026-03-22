import scrapy
import json


# post 请求
class BaidufanyiSpider(scrapy.Spider):
    name = "baidufanyi"
    # post请求如果没有参数是无效的，parse方法也是无效的
    # 使用start_requests方法
    allowed_domains = ["fanyi.baidu.com"]
    start_urls = ["https://fanyi.baidu.com/sug"]

    # def parse(self, response):
    #     pass

    def start_request(self):
        url = "https://fanyi.baidu.com/sug"

#         参数
        data = {
            'kw':"final"
        }
#         发送请求
        yield scrapy.FormRequest(url=url,data=data,callback=self.parse)

    def parse(self,response):
        content = response.text
        content = json.loads(content)
        print(content)



