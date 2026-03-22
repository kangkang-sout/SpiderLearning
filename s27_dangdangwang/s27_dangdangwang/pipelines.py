# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class S27DangdangwangPipeline:
    # 解决频繁打开文件的问题
    # 在爬虫文件之前执行的一个方法

    def __init__(self):
        self.fp = open('book.json', 'w', encoding='utf-8')

    def process_item(self, item, spider):
        # 用a 不能用 w ，a是追加，使用w会将前面的内容覆盖
        # 不建议使用这种方式，文件操作过于频繁
        # with open('book.json','a',encoding='utf-8') as fp:
        #     # item是一个对象，，而write只能接收字符串
        #     fp.write(str(item))
        self.fp.write(str(item))

        return item

    # 在爬虫文件之后执行的一个方法
    def close_sipder(self, spider):
        self.fp.close()

    # 开启新管道


import urllib.request


class NewDangDangPipeline:
    def process_item(self, item, spider):
        url = item.get('src')
        filename = './books/' + item.get('name') + '.jpg'
        urllib.request.urlretrieve(url=url, filename=filename)
        return item