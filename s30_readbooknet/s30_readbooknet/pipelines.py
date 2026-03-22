# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
from scrapy.utils.project import get_project_settings
# 加载setting文件
import pymysql



class S30ReadbooknetPipeline:

    def __init__(self):
        self.fp = open('books.json','w',encoding='utf-8')


    def process_item(self, item, spider):
        self.fp.write(str(item))
        return item

    def close_fp(self):
        self.fp.close()


# DB_HOST = 'localhost'
# DB_PORT = 3306
# DB_USER = 'root'
# DB_PASS = '123456'
# DB_NAME = 'spider'
# DB_CHARSET = 'utf8'


class MySqlPipeline:

    # 连接mysql
    def __init__(self):
        settings = get_project_settings()
        self.host = settings['DB_HOST']
        self.port = settings['DB_PORT']
        self.user = settings['DB_USER']
        self.password = settings['DB_PASS']
        self.database = settings['DB_NAME']
        self.charset = settings['DB_CHARSET']
        self.connect()

    def connect(self):
        self.conn = pymysql.connect(host=self.host, port=self.port, user=self.user, password=self.password, database=
        self.database, charset=self.charset)
        self.cursor = self.conn.cursor()



    def process_item(self, item, spider):
        sql = "insert into book(name,src) values('%s','%s')" % (item['name'],item['src'])
        self.cursor.execute(sql)
        self.conn.commit()

        return item


    # 断开连接
    def close_fp(self):
        self.cursor.close()
        self.conn.close()


